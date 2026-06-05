#!/usr/bin/env python3
# -*- coding: utf-8 -*-1

from geometry_msgs.msg import Twist
from std_msgs.msg import Float32, Bool
import os
import re
import time
import rclpy
from rclpy.node import Node
from interfaces.msg import TrafficRuleInput



# 全局变量定义
redgreenmark = 0
stopmark = 0
slowsign = 0
slowmark = 0
leftsign = 0
leftmark = 0
rightsign = 0
rightmark = 0
turnmark = 0
crosswalksign = 0
rampsign = 0
rampmark = 0
noentrysign = 0
noentrymark = 0
noentry_turnmark = 0
peoplesign = 0
peoplemark = 0
emergetime = 0
Slowmark = 0
wait_flag_sign = 0

# 巡线转弯检测
current_turn_severity = 0.0   # 当前巡线转弯强度 (0~1)
turn_severity_threshold = 0.05 # (保留兼容，左右转已不再依赖此阈值)
# 时间记录变量
time2 = 0.0  # 左转开始计时时间
time3 = 0.0  # 左转执行计时时间
time4 = 0.0  # 人行道计时时间 
time5 = 0.0  # 减速标志计时时间
time6 = 0.0  # 进入匝道计时时间
time7 = 0.0  # 驶出匝道计时时间
time8 = 0.0  # 右转开始计时时间
time9 = 0.0  # 右转执行计时时间
time10 = 0.0 # 禁止通行开始计时时间
time11 = 0.0 # 禁止通行执行时间
time12 = 0.0 # 看见行人的时间
time13 = 0.0 # 减速持续时间
slowedtime = 0.0  # 减速持续时间
turn_cooldown_until = 0.0  # 左/右转完成后冷却截止时间
turn_seen = False  # 是否已识别过左转或右转标志

# 参数配置
redarea = 0
turnleft_angular_z = 1.3
turnright_angular_z  = -1.3
ramp_turnright_angular_z_2 = 0.4 # 保留兼容旧配置，当前匝道逻辑不再固定出匝道右转
turnleftdelay = 0.6 # 左转前等待时间 
turnrightdelay = 0.6 # 右转前等待时间
turnningtime = 2.0  # 转向执行时间
wait_left = 11.8 #第一次左转后等待一段时间左转一点点
wait_right = 12.5 # 出匝道后右转一点点
crosswalkdelay = 0.1 # 识别到人行道后的延迟时间
slowdelay = 1.4  # 减速前等待时间
slowspeed = 0.05  # 减速后的速度
rampdelay = 0.2  # 识别到匝道后的短暂缓冲，期间完全交给巡线
ramp_assist_duration = 2.4  # 匝道辅助持续时间；巡线仍是主控
ramp_assist_bias = -0.28  # 匝道辅助右偏角速度，负值表示向右
ramp_assist_speed_scale = 0.85  # 辅助期间轻微降速，给巡线更多修正时间
ramp_lane_dev_threshold = 40.0  # 只有巡线偏差大于该阈值时，才允许用巡线的右转接管匝道
ramp_force_right_angular_z = -1.3  # 匝道辅助期间默认强制右转角速度
ramp_assist_max_angular_z = 2.6  # 辅助后角速度限幅，默认与巡线最大角速度接近
ramp_rearm_delay = 5.0  # 匝道辅助结束后的重触发冷却
ramp_cooldown_until = 0.0
warning_min_area = 0.026  # 警告标志面积阈值，防止远处提前触发
noentry_turnningtime = 1.2 # 禁止通行的左转时间
no_entry_turnleft_angular_z = 2 # 禁止通行左转角度
warning_rearm_delay = 3.0  # 警告避让完成后的重触发冷却
warning_cooldown_until = 0.0
peopledelay = 1.0 # 看见行人后的延迟时间 
delay1 = 0.4 # 识别到减速后进入低速前的缓冲时间
delay2 = 0.0 # 保留参数兼容旧配置；限速标志不再触发固定右转
slowrightturn = 0.0 # 限速只减速，不主动右转
slowtimedelay = 24.0 #减速时间


# 状态定义
STATE_NORMAL = 0  # 正常行驶状态
STATE_RED_LIGHT = 1  # 红灯状态
STATE_GREEN_LIGHT = 2  # 绿灯状态
STATE_LEFT_SIGN = 3  # 检测到左转标志状态
STATE_LEFT_TURNING = 4  # 正在左转状态
STATE_CROSSWALK = 5  # 人行道状态
STATE_SLOW_SIGN = 6  # 减速标志状态
STATE_SLOWING = 7  # 正在减速状态
STATE_RAMP_ENTER = 8 # 进入匝道状态
STATE_RAMP_EXIT = 9 # 驶出匝道状态
STATE_RIGHT_SIGN = 10 #检测到右转标志状态
STATE_RIGHT_TURNING = 11  # 正在右转状态
STATE_NO_ENTRY_SIGN = 12 # 检测到禁止通行标识状态
STATE_NO_ENTRY_LEFT_TURNING = 13 # 正在禁止通行的左转状态
STATE_PEOPLE = 14 # 看见行人出现状态

current_state = STATE_NORMAL  # 初始状态为正常行驶
cmd_pub = None
internal_memory_path = '/opt/nvidia/deepstream/deepstream-6.0/sources/DeepStream-Yolo/nvdsinfer_custom_impl_Yolo/internal_memory.txt'
use_rule_input_topic = False
latest_rule_sign = ""
latest_rule_area = 0.0
latest_rule_stamp = 0.0
latest_rule_confidence = 0.0
latest_rule_confirmed = False
rule_input_timeout_sec = 1.0
turn_sign_min_confidence = 0.70
turn_sign_max_turn_severity = 0.60
ramp_min_area = 0.023  # 匝道标志面积阈值，防止远处提前触发
last_ignored_turn_sign_log_time = 0.0
state_before_people = STATE_NORMAL
last_active_cmd = Twist()
cmd_before_people = Twist()
sign_detection_enabled = False  # 启动延迟结束后自动开启
startup_delay_sec = 1.9  # 收到第一个运动指令后等待秒数，期间小车不动
post_turn_lane_gap = False  # 转弯完成后进入巡线模式（忽略标志）
post_turn_lane_gap_time = 0.0  # 转弯完成的时间戳
post_turn_lane_gap_delay = 16.5  # 转弯完成后延迟16.5秒再左转
post_turn_lane_gap_done = False  # 本次是否已触发过延迟左转
post_second_turn_until = 0.0  # 第二次转弯完成后延迟识别标志的截止时间
startup_time = 0.0  # 首次收到非零速度的时间戳
first_turn_done = False  # 第一次转弯是否已完成，完成后才开始巡线
startup_seen_sign = ""  # 启动延迟期间已识别的转弯标志
crosswalksign_pending = 0  # 空缺期看到的人行横道，空缺期结束后执行
second_turn_completed = False  # 第二次转弯是否已完成

# T 字路口左转承诺状态机。它只接管 T 口这一段，其他时间仍使用原来的巡线/标志逻辑。
T_LEFT_IDLE = 0
T_LEFT_PREPARE = 1
T_LEFT_COMMIT = 2
T_LEFT_RECOVER = 3
t_left_state = T_LEFT_IDLE
t_left_done = False
t_left_state_start = 0.0
t_left_candidate_count = 0
t_left_recover_stable_count = 0
t_left_last_angular_z = None
t_left_angular_jump_count = 0
t_left_last_log_time = 0.0
t_left_note_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "note.txt")
t_left_candidate_frames = 4
t_left_prepare_duration = 0.25
t_left_commit_duration = 0.95
t_left_recover_min_duration = 0.50
t_left_recover_max_duration = 0.75
t_left_prepare_linear_x = 0.06
t_left_prepare_angular_z = 0.18
t_left_commit_linear_x = 0.04
t_left_commit_angular_z = 0.95
t_left_recover_linear_x = 0.08
t_left_recover_angular_z = 0.28
t_left_error_abs_threshold = 120.0
t_left_severity_threshold = 0.82
t_left_angular_jump_threshold = 0.85
t_left_fake_center_dev_abs = 8.0
t_left_fake_center_turn_abs = 0.06
t_left_enable_after_first_turn = True
t_left_min_run_sec = 4.0
t_left_use_post_turn_gap = True


def clone_twist(src: Twist) -> Twist:
    msg = Twist()
    msg.linear.x = float(src.linear.x)
    msg.linear.y = float(src.linear.y)
    msg.linear.z = float(src.linear.z)
    msg.angular.x = float(src.angular.x)
    msg.angular.y = float(src.angular.y)
    msg.angular.z = float(src.angular.z)
    return msg


def has_motion(src: Twist) -> bool:
    return any(
        abs(value) > 1e-6
        for value in (
            float(src.linear.x),
            float(src.linear.y),
            float(src.linear.z),
            float(src.angular.x),
            float(src.angular.y),
            float(src.angular.z),
        )
    )


def clamp_float(value: float, lower: float, upper: float) -> float:
    return max(lower, min(upper, value))


def load_legacy_rule_input():
    try:
        with open(internal_memory_path, 'r') as txt:
            sign = txt.readline().strip()
            area_line = txt.readline().strip()
        try:
            area = float(area_line) if area_line else 0.0
        except ValueError:
            area = 0.0
        return sign, area
    except Exception:
        return "", 0.0


def load_rule_input():
    global latest_rule_sign, latest_rule_area, latest_rule_stamp
    global latest_rule_confidence, latest_rule_confirmed
    global use_rule_input_topic, rule_input_timeout_sec
    if use_rule_input_topic:
        if latest_rule_stamp > 0.0 and (time.time() - latest_rule_stamp) > rule_input_timeout_sec:
            latest_rule_sign = ""
            latest_rule_area = 0.0
            latest_rule_confidence = 0.0
            latest_rule_confirmed = False
        if latest_rule_sign:
            return latest_rule_sign, latest_rule_area
        return load_legacy_rule_input()

    return load_legacy_rule_input()


def _extract_note_float(pattern, text):
    match = re.search(pattern, text, flags=re.IGNORECASE)
    if not match:
        return None
    try:
        return float(match.group(1))
    except ValueError:
        return None


def load_t_left_note_state():
    try:
        with open(t_left_note_path, "r", encoding="utf-8", errors="ignore") as note:
            text = note.read().strip()
    except Exception:
        return None

    if not text:
        return None

    numbers = []
    for raw in re.findall(r"[-+]?\d+(?:\.\d+)?", text):
        try:
            numbers.append(float(raw))
        except ValueError:
            pass

    deviation = _extract_note_float(r"\b(?:dev|deviation|error|vtherror)\s*[:=]\s*([-+]?\d+(?:\.\d+)?)", text)
    turn = _extract_note_float(r"\b(?:turn|severity)\s*[:=]\s*([-+]?\d+(?:\.\d+)?)", text)
    if deviation is None and numbers:
        deviation = numbers[0]
    if turn is None and len(numbers) >= 2:
        turn = numbers[1]

    upper_text = text.upper()
    return {
        "text": upper_text,
        "deviation": deviation,
        "turn": turn,
        "center_ghost": "CENTER_GHOST" in upper_text,
        "locked_left": "LOCKED_LEFT" in upper_text,
    }


def is_t_left_allowed_to_detect():
    if t_left_done or t_left_state != T_LEFT_IDLE:
        return False
    if t_left_use_post_turn_gap:
        return False
    if first_turn_done:
        return True
    if t_left_enable_after_first_turn and startup_time > 0.0:
        return (time.time() - startup_time) >= t_left_min_run_sec
    return current_state in (STATE_NORMAL, STATE_SLOWING)


def update_t_left_candidate(msg_old, timenow):
    global t_left_candidate_count, t_left_angular_jump_count, t_left_last_angular_z
    global t_left_last_log_time

    if not is_t_left_allowed_to_detect():
        t_left_candidate_count = 0
        t_left_angular_jump_count = 0
        t_left_last_angular_z = float(msg_old.angular.z)
        return False

    note_state = load_t_left_note_state()
    deviation = note_state["deviation"] if note_state else None
    turn = note_state["turn"] if note_state else None

    note_unreliable = False
    reason = ""
    if deviation is not None:
        if abs(deviation + 128.0) < 1e-3:
            note_unreliable = True
            reason = "note deviation -128"
        elif abs(deviation) >= t_left_error_abs_threshold:
            note_unreliable = True
            reason = f"note deviation {deviation:.1f}"
    if not note_unreliable and turn is not None and turn >= t_left_severity_threshold:
        note_unreliable = True
        reason = f"note turn {turn:.2f}"

    fake_center = False
    if note_state and note_state["center_ghost"] and note_state["locked_left"]:
        dev_ok = deviation is None or abs(deviation) <= t_left_fake_center_dev_abs
        turn_ok = turn is None or abs(turn) <= t_left_fake_center_turn_abs
        fake_center = dev_ok and turn_ok
        if fake_center:
            reason = "CENTER_GHOST LOCKED_LEFT fake center"

    angular_z = float(msg_old.angular.z)
    if t_left_last_angular_z is None:
        angular_jump = False
    else:
        angular_jump = abs(angular_z - t_left_last_angular_z) >= t_left_angular_jump_threshold
    t_left_last_angular_z = angular_z

    if angular_jump:
        t_left_angular_jump_count += 1
    else:
        t_left_angular_jump_count = 0

    jump_unreliable = t_left_angular_jump_count >= 2
    if jump_unreliable:
        reason = f"angular jump x{t_left_angular_jump_count}"

    candidate = note_unreliable or fake_center or jump_unreliable
    if candidate:
        t_left_candidate_count += 1
    else:
        t_left_candidate_count = 0

    if candidate and timenow - t_left_last_log_time > 0.4:
        print(f'T-left candidate {t_left_candidate_count}/{t_left_candidate_frames}: {reason}')
        t_left_last_log_time = timenow

    return t_left_candidate_count >= t_left_candidate_frames


def start_t_left_prepare(timenow):
    global t_left_state, t_left_state_start, t_left_candidate_count
    global post_turn_lane_gap, post_turn_lane_gap_done

    t_left_state = T_LEFT_PREPARE
    t_left_state_start = timenow
    t_left_candidate_count = 0
    post_turn_lane_gap = False
    post_turn_lane_gap_done = True
    print('T-left commit: enter PREPARE, normal lane passthrough disabled')


def publish_t_left_cmd(pub, linear_x, angular_z):
    msg = Twist()
    msg.linear.x = float(linear_x)
    msg.angular.z = float(angular_z)
    pub.publish(msg)


def t_left_lane_stable():
    note_state = load_t_left_note_state()
    if note_state is None:
        return False
    deviation = note_state["deviation"]
    turn = note_state["turn"]
    if deviation is None:
        return False
    if abs(deviation + 128.0) < 1e-3 or abs(deviation) > 55.0:
        return False
    if turn is not None and turn > 0.55:
        return False
    return True


def handle_t_left_state(timenow, pub):
    global t_left_state, t_left_state_start, t_left_done, t_left_recover_stable_count
    global post_second_turn_until, second_turn_completed

    elapsed = timenow - t_left_state_start

    if t_left_state == T_LEFT_PREPARE:
        if elapsed < t_left_prepare_duration:
            publish_t_left_cmd(pub, t_left_prepare_linear_x, t_left_prepare_angular_z)
            return True
        t_left_state = T_LEFT_COMMIT
        t_left_state_start = timenow
        print('T-left commit: enter COMMIT')
        publish_t_left_cmd(pub, t_left_commit_linear_x, t_left_commit_angular_z)
        return True

    if t_left_state == T_LEFT_COMMIT:
        if elapsed < t_left_commit_duration:
            publish_t_left_cmd(pub, t_left_commit_linear_x, t_left_commit_angular_z)
            return True
        t_left_state = T_LEFT_RECOVER
        t_left_state_start = timenow
        t_left_recover_stable_count = 0
        print('T-left commit: enter RECOVER')
        publish_t_left_cmd(pub, t_left_recover_linear_x, t_left_recover_angular_z)
        return True

    if t_left_state == T_LEFT_RECOVER:
        if t_left_lane_stable():
            t_left_recover_stable_count += 1
        else:
            t_left_recover_stable_count = 0
        if elapsed >= t_left_recover_min_duration and (
            elapsed >= t_left_recover_max_duration or t_left_recover_stable_count >= 4
        ):
            t_left_state = T_LEFT_IDLE
            t_left_done = True
            post_second_turn_until = time.time() + 1.0
            second_turn_completed = True
            print('T-left commit: done, return to normal lane following')
            return False
        publish_t_left_cmd(pub, t_left_recover_linear_x, t_left_recover_angular_z)
        return True

    return False


def should_ignore_turn_sign(sign):
    global current_turn_severity, latest_rule_confidence, latest_rule_confirmed
    global use_rule_input_topic, turn_sign_min_confidence, turn_sign_max_turn_severity
    global last_ignored_turn_sign_log_time

    if sign not in ("4", "100"):
        return False

    reason = ""
    if use_rule_input_topic and sign != latest_rule_sign:
        reason = "legacy fallback while topic is active"
    elif use_rule_input_topic and (
        not latest_rule_confirmed or latest_rule_confidence < turn_sign_min_confidence
    ):
        reason = f"low confidence {latest_rule_confidence:.2f}"
    elif current_turn_severity > turn_sign_max_turn_severity:
        reason = f"lane turn severity {current_turn_severity:.2f}"

    if not reason:
        return False

    now = time.time()
    if now - last_ignored_turn_sign_log_time > 0.5:
        print(f"ignore turn sign {sign}: {reason}")
        last_ignored_turn_sign_log_time = now
    return True


def callback(msg_old):
    global current_state, redgreenmark, stopmark, slowsign, slowmark, leftsign, leftmark, rightsign, rightmark, turnmark, crosswalksign,noentry_turnmark,noentrymark
    global time2, time3, time4, time5, slowedtime, time6,time11,time10
    global turnleftdelay, turnningtime, crosswalkdelay, slowdelay, redarea, turnleft_angular_z, slowspeed
    global state_before_people, last_active_cmd, cmd_before_people
    global sign_detection_enabled, startup_delay_sec, startup_time, post_second_turn_until
    global cmd_pub, post_turn_lane_gap, post_turn_lane_gap_done, post_turn_lane_gap_delay, post_turn_lane_gap_time
    global first_turn_done, startup_seen_sign, crosswalksign_pending, second_turn_completed

    if not hasattr(callback, '_logged'):
        callback._logged = True
        print(f'[velpub] callback first call, sign_det={sign_detection_enabled}, '
              f'first_turn_done={first_turn_done}, '
              f'gap={post_turn_lane_gap}, gap_done={post_turn_lane_gap_done}, '
              f'state={current_state}')

    # 第一次转弯前：直行 + 延迟期间同时检测标志，延迟结束后立即执行已识别的转弯
    if not first_turn_done:
        if cmd_pub is None:
            return
        # 收到第一个运动指令后开始计时
        if has_motion(msg_old) and startup_time == 0.0:
            startup_time = time.time()
            print(f'startup: straight mode, waiting {startup_delay_sec}s')
        # 延迟期间：直行 + 检测标志（存储结果）
        sign, area = load_rule_input()
        if startup_time > 0.0 and (time.time() - startup_time) < startup_delay_sec:
            if sign in ('4', '100'):
                startup_seen_sign = sign  # 存储已识别的转弯标志
            msg = Twist()
            msg.linear.x = 0.25
            msg.angular.z = 0.0
            cmd_pub.publish(msg)
            return
        # 延迟结束后：执行已识别的转弯，或继续检测
        if startup_seen_sign in ('4', '100'):
            sign = startup_seen_sign
        if sign in ('4', '100'):
            # 启动阶段的转弯标志不检查 should_ignore_turn_sign，延迟期间已识别
            first_turn_done = True
            sign_detection_enabled = True
            if sign == '4':
                leftsign = 1
                turn_seen = True
                current_state = STATE_LEFT_TURNING
                print('startup: executing left turn')
            else:
                rightsign = 1
                turn_seen = True
                current_state = STATE_RIGHT_TURNING
                print('startup: executing right turn')
            msg = clone_twist(msg_old)
            cmd_pub.publish(msg)
        else:
            # 延迟结束但未识别到转弯标志，继续直行
            msg = Twist()
            msg.linear.x = 0.25
            msg.angular.z = 0.0
            cmd_pub.publish(msg)
        return

    timenow = time.time()

    if cmd_pub is None:
        return

    if t_left_state != T_LEFT_IDLE:
        if handle_t_left_state(timenow, cmd_pub):
            return
    elif update_t_left_candidate(msg_old, timenow):
        start_t_left_prepare(timenow)
        handle_t_left_state(timenow, cmd_pub)
        return

    if post_turn_lane_gap and not post_turn_lane_gap_done and current_state == STATE_NORMAL:
        elapsed = timenow - post_turn_lane_gap_time
        if elapsed >= post_turn_lane_gap_delay:
            post_turn_lane_gap_done = True
            post_turn_lane_gap = False
            if not t_left_done:
                print(f'post-turn gap {elapsed:.1f}s, starting T-left commit')
                start_t_left_prepare(timenow)
                handle_t_left_state(timenow, cmd_pub)
                return
            leftsign = 1
            turnmark = 0
            current_state = STATE_LEFT_TURNING
            print(f'post-turn timer {elapsed:.1f}s, turning left')

    # 第二次转弯完成后短暂延迟再识别标志
    if post_second_turn_until > 0.0 and timenow < post_second_turn_until:
        if cmd_pub is not None:
            cmd_pub.publish(msg_old)
        return

    # 第二次转弯延迟结束后，检查空缺期存储的人行横道标志
    if crosswalksign_pending == 1 and second_turn_completed and current_state == STATE_NORMAL:
        crosswalksign_pending = 0
        crosswalksign = 1
        current_state = STATE_CROSSWALK
        print('crosswalk pending triggered after gap+second turn')

    slowspeed = msg_old.linear.x * 0.7  # 减速速度为原速度的一半

    if current_state != STATE_PEOPLE and has_motion(msg_old):
        last_active_cmd = clone_twist(msg_old)

    # 读取标志检测结果
    sign, area = load_rule_input()
    pub = cmd_pub
    msg = Twist()

    if sign == '9' and current_state != STATE_PEOPLE:
        state_before_people = current_state
        cmd_before_people = clone_twist(msg_old) if has_motion(msg_old) else clone_twist(last_active_cmd)
        current_state = STATE_PEOPLE

    dispatch_state(msg_old, msg, sign, area, timenow, pub)


def dispatch_state(msg_old, msg, sign, area, timenow, pub):
    global current_state

    if current_state == STATE_NORMAL:
        handle_normal_state(msg_old, msg, sign, area, timenow, pub)
    elif current_state == STATE_RED_LIGHT:
        handle_red_light_state(msg_old, msg, sign, pub)
    elif current_state == STATE_GREEN_LIGHT:
        handle_green_light_state(msg_old, msg, pub)
    elif current_state == STATE_CROSSWALK:
        handle_crosswalk_state(msg_old, msg, timenow, pub)
    elif current_state == STATE_SLOW_SIGN:
        handle_slow_sign_state(msg_old, msg, sign, timenow, pub)
    elif current_state == STATE_SLOWING:
        handle_slowing_state(msg_old, msg, sign, timenow, pub)
    elif current_state == STATE_RAMP_ENTER:
        handle_ramp_enter_state(msg_old, msg, timenow, pub)
    elif current_state == STATE_RAMP_EXIT:
        handle_ramp_exit_state(msg_old, msg, timenow, pub)
    elif current_state == STATE_NO_ENTRY_SIGN:
        handle_no_entry_sign_state(msg_old, msg, timenow, pub)
    elif current_state == STATE_NO_ENTRY_LEFT_TURNING:
        handle_no_entry_left_turning_state(msg_old, msg, timenow, pub)
    elif current_state == STATE_PEOPLE:
        handle_people_emerge_state(msg_old, msg, sign, area, timenow, pub)
    elif current_state == STATE_RIGHT_TURNING:
        handle_right_turning_state(msg_old, msg, timenow, pub)
    elif current_state == STATE_LEFT_TURNING:
        handle_left_turning_state(msg_old, msg, timenow, pub)
    else:
        current_state = STATE_NORMAL
        handle_normal_state(msg_old, msg, sign, area, timenow, pub)


def handle_normal_state(msg_old, msg, sign, area, timenow, pub):
    global current_state, redgreenmark, leftsign, crosswalksign, slowsign, rampsign, rightsign, noentrysign, peoplesign, emergetime, time10, time11, time   , wait_left, time3, wait_flag_sign, turn_cooldown_until, turn_seen, post_turn_lane_gap
    global noentry_turnmark, no_entry_turnleft_angular_z
    global ramp_cooldown_until, crosswalksign_pending, warning_cooldown_until
    temptime = time.time()

    # 弯道空缺检测阶段：纯巡线，忽略所有标志
    if post_turn_lane_gap:
        if sign == '0' and crosswalksign == 0:
            crosswalksign_pending = 1
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        pub.publish(msg)
        return

    if should_ignore_turn_sign(sign):
        sign = ""

    if sign != '2' and rampsign == 1:
        rampsign = 0
        print('ramp sign cleared, ready again')

    if sign != '8' and noentrysign == 1:
        noentrysign = 0
        print('warning sign cleared, ready again')

    if sign == '5':  # 红灯
        current_state = STATE_RED_LIGHT
        msg.linear.x = 0.0
        msg.angular.z = 0.0
        print('red pub')
    elif sign == '0' and crosswalksign == 0 and turn_seen:  # 人行道标志（需先识别过左右转）
        crosswalksign = 1
        current_state = STATE_CROSSWALK
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        print('crosswalk_line sign')
    elif sign == '7' and slowsign == 0:  # 减速标志
        slowsign = 1
        current_state = STATE_SLOW_SIGN
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        print('slow sign')
    elif sign == '2' and timenow < ramp_cooldown_until:
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
    elif sign == '2' and rampsign == 0 and area >= ramp_min_area:  # 匝道标志
        rampsign = 1
        current_state = STATE_RAMP_ENTER
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        print(f'ramp assist sign, area={area:.5f}')
    elif sign == '2' and rampsign == 0:
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        print(f'ramp sign ignored, area={area:.5f} < {ramp_min_area:.5f}')
    elif sign == '8' and timenow < warning_cooldown_until:
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
    elif sign == '8' and noentrysign == 0 and area >= warning_min_area:  # 禁止通行标志
        noentrysign = 1
        current_state = STATE_NO_ENTRY_LEFT_TURNING
        noentry_turnmark = 1
        time11 = timenow
        msg.linear.x = 0.0
        msg.angular.z = no_entry_turnleft_angular_z
        print(f'warning sign, area={area:.5f}, start left now')
    elif sign == '8' and noentrysign == 0:
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        print(f'warning sign ignored, area={area:.5f} < {warning_min_area:.5f}')
    elif sign == '4' and leftsign == 0 and rightsign == 0 and timenow > turn_cooldown_until:  # 左转标志，立即执行
        leftsign = 1
        turn_seen = True
        current_state = STATE_LEFT_TURNING
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        print('left sign detected, turn now')
    elif sign == '100' and leftsign == 0 and rightsign == 0 and timenow > turn_cooldown_until:  # 右转标志，立即执行
        rightsign = 1
        turn_seen = True
        current_state = STATE_RIGHT_TURNING
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        print('right sign detected, turn now')
    elif wait_flag_sign == 0 and leftsign == 1 and temptime - time3 > wait_left:
        wait_flag_sign = 1
        current_state = STATE_LEFT_TURNING
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        print("left after wait")
    else:  # 无特殊标志，正常行驶
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z * 1.2
        print('normal pub')

    pub.publish(msg)


# 处理进入匝道状态
def handle_ramp_enter_state(msg_old, msg, timenow, pub):
    global current_state, time6, rampmark, rampsign, rampdelay, ramp_cooldown_until
    global ramp_assist_duration, ramp_assist_bias, ramp_assist_speed_scale
    global ramp_assist_max_angular_z, ramp_rearm_delay
    global ramp_lane_dev_threshold, ramp_force_right_angular_z

    if rampmark == 0:
        rampmark = 1
        time6 = timenow
        elapsed = 0.0
    else:
        elapsed = timenow - time6

    assist_start = rampdelay
    assist_end = rampdelay + ramp_assist_duration

    if elapsed < assist_start:
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        print('before ramp assist, lane following')
    elif elapsed < assist_end:
        note_state = load_t_left_note_state()
        deviation = None if note_state is None else note_state.get("deviation")
        if deviation is not None and abs(float(deviation) + 128.0) < 1e-3:
            deviation = None

        lane_right_allowed = (
            deviation is not None
            and float(deviation) > ramp_lane_dev_threshold
            and float(msg_old.angular.z) < 0.0
        )

        msg.linear.x = msg_old.linear.x * ramp_assist_speed_scale

        if lane_right_allowed:
            target_angular_z = float(msg_old.angular.z) + ramp_assist_bias
            mode = "lane-right"
        else:
            target_angular_z = ramp_force_right_angular_z
            mode = "force-right"

        msg.angular.z = clamp_float(
            target_angular_z,
            -ramp_assist_max_angular_z,
            0.0,
        )
        dev_text = "None" if deviation is None else f"{float(deviation):.1f}"
        print(
            f'ramp assist mode={mode}, dev={dev_text}, lane={msg_old.angular.z:.2f}, '
            f'out={msg.angular.z:.2f}'
        )
    else:
        current_state = STATE_NORMAL
        rampmark = 0
        rampsign = 0
        ramp_cooldown_until = timenow + ramp_rearm_delay
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        print('ramp assist done, back to lane following')

    pub.publish(msg)


# 处理驶出匝道状态
def handle_ramp_exit_state(msg_old, msg, timenow, pub):
    global current_state, rampmark, rampsign, ramp_cooldown_until, ramp_rearm_delay

    current_state = STATE_NORMAL
    rampmark = 0
    rampsign = 0
    ramp_cooldown_until = timenow + ramp_rearm_delay
    msg.linear.x = msg_old.linear.x
    msg.angular.z = msg_old.angular.z
    print('ramp exit state passthrough, back to lane following')

    pub.publish(msg)


def handle_red_light_state(msg_old, msg, sign, pub):
    global current_state

    # 红灯状态下等待绿灯
    if sign == '3':  # 绿灯
        current_state = STATE_GREEN_LIGHT
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        print('green pub')
    else:  # 继续停止
        msg.linear.x = 0.0
        msg.angular.z = 0.0
        print('red pub')

    pub.publish(msg)


def handle_green_light_state(msg_old, msg, pub):
    global current_state

    # 绿灯状态后返回正常状态
    #green_sign = 1
    #time20 = time.time()
    current_state = STATE_NORMAL
    msg.linear.x = msg_old.linear.x
    msg.angular.z = msg_old.angular.z
    print('normal pub')
    pub.publish(msg)


def handle_left_sign_state(msg_old, msg, timenow, pub):
    global current_state, time3, turnmark, turnleft_angular_z

    # 检测到左转标志，立即执行转弯
    if turnmark == 0:
        turnmark = 1
        time3 = timenow
        msg.linear.x = 0.0
        msg.angular.z = turnleft_angular_z
        print('turn left')
    elif (timenow - time3) < turnningtime:
        msg.linear.x = 0.0
        msg.angular.z = turnleft_angular_z
        print('turn left')
    else:
        current_state = STATE_NORMAL
        turnmark = 0

    pub.publish(msg)


def handle_left_turning_state(msg_old, msg, timenow, pub):
    global current_state, time3, turnmark, turnleft_angular_z, turn_cooldown_until, post_turn_lane_gap, post_turn_lane_gap_time, post_turn_lane_gap_done, leftsign, wait_flag_sign
    global post_second_turn_until, second_turn_completed

    # 执行左转动作，第一帧立即开始转
    if turnmark == 0:
        turnmark = 1
        time3 = timenow
        msg.linear.x = 0.0
        msg.angular.z = turnleft_angular_z
        print('turn left')
    elif (timenow - time3) < turnningtime:
        msg.linear.x = 0.0
        msg.angular.z = turnleft_angular_z
        print('turn left')
    #elif (timenow - time3) >= turnningtime and (timenow - time3) < (turnningtime + 8.0):
        #msg.linear.x = msg_old.linear.x
        #msg.angular.z = msg_old.angular.z
        #print('拐弯中')
    #elif (timenow - time3) > (turnningtime + 8.0) and (timenow - time3) < (turnningtime + 10.0):
        #msg.linear.x = 0
        #msg.angular.z = 1.5
        #print('出弯道')
    else:  # 左转完成，返回正常状态
        current_state = STATE_NORMAL
        turnmark = 0
        leftsign = 0
        wait_flag_sign = 0
        turn_cooldown_until = time.time() + 2.5
        if not post_turn_lane_gap_done:
            post_turn_lane_gap = True
            post_turn_lane_gap_time = time.time()
            print(f'left turn done, gap timer started, delay={post_turn_lane_gap_delay}s')
        else:
            post_second_turn_until = time.time() + 1
            second_turn_completed = True
            print('left turn done (second), no gap')
        # 第二次转弯完成后不再进入巡线模式，直接恢复正常标志检测

    pub.publish(msg)


def handle_right_sign_state(msg_old, msg, timenow, pub):
    global current_state, time9, turnmark, turnright_angular_z

    # 检测到右转标志，立即执行转弯
    if turnmark == 0:
        turnmark = 1
        time9 = timenow
        msg.linear.x = 0.0
        msg.angular.z = turnright_angular_z
        print('turn right')
    elif (timenow - time9) < turnningtime:
        msg.linear.x = 0.0
        msg.angular.z = turnright_angular_z
        print('turn right')
    else:
        current_state = STATE_NORMAL
        turnmark = 0

    pub.publish(msg)


def handle_right_turning_state(msg_old, msg, timenow, pub):
    global current_state, time9, turnmark, turnright_angular_z, turn_cooldown_until, post_turn_lane_gap, post_turn_lane_gap_time, post_turn_lane_gap_done

    # 执行右转动作，第一帧立即开始转
    if turnmark == 0:
        turnmark = 1
        time9 = timenow
        msg.linear.x = 0.0
        msg.angular.z = turnright_angular_z
        print('turn right')
    elif (timenow - time9) < turnningtime:
        msg.linear.x = 0.0
        msg.angular.z = turnright_angular_z
        print('turn right')
    else:  # 右转完成，返回正常状态
        current_state = STATE_NORMAL
        turnmark = 0
        turn_cooldown_until = time.time() + 2.5
        post_turn_lane_gap = True
        post_turn_lane_gap_time = time.time()
        post_turn_lane_gap_done = False

    pub.publish(msg)


def handle_crosswalk_state(msg_old, msg, timenow, pub):
    global current_state, time4, stopmark

    # 人行道状态处理
    if stopmark == 0:
        stopmark = 1
        time4 = timenow
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
    elif (timenow - time4) < crosswalkdelay:  # 人行道前的延迟
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        print('before crosswalk_line stop')
    elif crosswalkdelay < (timenow - time4) and (timenow - time4) < (crosswalkdelay + 4.0):  # 在人行道前停止
        msg.linear.x = 0.0
        msg.angular.z = 0.0
        print('stop')
    elif (timenow - time4) >= (crosswalkdelay + 2.0) and (timenow - time4) < (crosswalkdelay + 3.0):
        msg.linear.x = 0.0
        msg.angular.z = 1.5
    else:  # 停止结束，继续行驶
        current_state = STATE_NORMAL
        stopmark = 0

    pub.publish(msg)


def handle_slow_sign_state(msg_old, msg, sign, timenow, pub):
    global current_state, time5, slowmark, slowspeed, delay1,delay2, slowrightturn, slowdelay

    # 检测到减速标志后的处理
    if slowmark == 0:
        slowmark = 1
        time5 = timenow
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
    elif (timenow - time5) < slowdelay:  # 减速前的延迟
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
    elif slowdelay <= (timenow - time5) < (slowdelay + delay1):
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z * 0.7
    else:  # 延迟结束，开始减速
        current_state = STATE_SLOWING
        slowmark = 0
        msg.linear.x = 0.1
        msg.angular.z = msg_old.angular.z *0.7
        print('slow pub')


    pub.publish(msg)

def handle_slowing_state(msg_old, msg, sign, timenow, pub):
    global current_state, slowtimedelay, Slowmark, time13, slowsign, slowmark

    # 减速行驶状态
    if sign == '1':  # 解除减速标志
        current_state = STATE_NORMAL
        Slowmark = 0
        slowmark = 0
        slowsign = 0
        time13 = 0.0
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        print('remove slow pub')
    elif Slowmark == 0:
        Slowmark = 1
        time13 = timenow
        msg.linear.x = 0.10
        msg.angular.z = msg_old.angular.z * 0.60
        print('slow pub')
    elif (timenow - time13) < slowtimedelay:
        msg.linear.x = 0.10
        msg.angular.z = msg_old.angular.z * 0.60
        print('slow pub')
    else:
        current_state = STATE_NORMAL
        Slowmark = 0
        slowmark = 0
        slowsign = 0
        time13 = 0.0
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        print('slow timeout, normal pub')
    pub.publish(msg)


def handle_no_entry_sign_state(msg_old, msg, timenow, pub):
    global current_state, time11, noentrymark, noentry_turnmark, no_entry_turnleft_angular_z

    # 兼容保留状态：不再等待，直接进入左转避让
    current_state = STATE_NO_ENTRY_LEFT_TURNING
    noentrymark = 0
    noentry_turnmark = 1
    time11 = timenow
    msg.linear.x = 0.0
    msg.angular.z = no_entry_turnleft_angular_z
    print('start no entry left')

    pub.publish(msg)


def handle_no_entry_left_turning_state(msg_old, msg, timenow, pub):
    global current_state, time11, noentry_turnmark, no_entry_turnleft_angular_z
    global noentrymark, noentrysign, warning_cooldown_until, warning_rearm_delay

    # 执行禁止通行的左转动作
    if noentry_turnmark == 0:
        noentry_turnmark = 1
        time11 = timenow
        msg.linear.x = 0.0
        msg.angular.z = no_entry_turnleft_angular_z
    elif (timenow - time11) < noentry_turnningtime:  # 正在左转
        msg.linear.x = 0.0
        msg.angular.z = no_entry_turnleft_angular_z
        print('turn no entry left')
    else:  # 左转完成，返回正常状态
        current_state = STATE_NORMAL
        noentry_turnmark = 0
        noentrymark = 0
        noentrysign = 0
        warning_cooldown_until = timenow + warning_rearm_delay

    pub.publish(msg)


def handle_people_emerge_state(msg_old, msg, sign, area, timenow, pub):
    global current_state, time12, peoplemark, state_before_people, cmd_before_people

    # 先检测到行人，进入停车态；只有行人移开后，才恢复之前状态
    if sign == '9':
        if peoplemark == 0:
            peoplemark = 1
            time12 = timenow
            print('people detected, stop')
        msg.linear.x = 0.0
        msg.angular.z = 0.0
        pub.publish(msg)
        return

    restored_state = state_before_people if state_before_people != STATE_PEOPLE else STATE_NORMAL
    resume_cmd = clone_twist(msg_old) if has_motion(msg_old) else clone_twist(cmd_before_people)
    current_state = restored_state
    peoplemark = 0
    time12 = 0.0
    print(f'people cleared, resume state={restored_state}')
    dispatch_state(resume_cmd, msg, sign, area, timenow, pub)

class VelpubNode(Node):
    def __init__(self):
        super().__init__("velpub")
        input_topic = str(self.declare_parameter("input_topic", "/cmd_vel_1").value)
        output_topic = str(self.declare_parameter("output_topic", "/cmd_vel").value)
        rule_input_topic = str(self.declare_parameter("rule_input_topic", "/traffic_sign/rule_input").value)
        declared_use_rule_input_topic = bool(
            self.declare_parameter("use_rule_input_topic", False).value
        )
        declared_internal_memory_path = str(
            self.declare_parameter(
                "internal_memory_path",
                '/opt/nvidia/deepstream/deepstream-6.0/sources/DeepStream-Yolo/nvdsinfer_custom_impl_Yolo/internal_memory.txt',
            ).value
        )
        declared_rule_input_timeout_sec = float(
            self.declare_parameter("rule_input_timeout_sec", 1.0).value
        )
        declared_turn_sign_min_confidence = float(
            self.declare_parameter("turn_sign_min_confidence", 0.70).value
        )
        declared_turn_sign_max_turn_severity = float(
            self.declare_parameter("turn_sign_max_turn_severity", 0.60).value
        )
        global ramp_min_area, warning_min_area, rampdelay, ramp_assist_duration, ramp_assist_bias
        global ramp_assist_speed_scale, ramp_lane_dev_threshold, ramp_force_right_angular_z
        global ramp_assist_max_angular_z, ramp_rearm_delay
        declared_ramp_min_area = float(self.declare_parameter("ramp_min_area", ramp_min_area).value)
        declared_warning_min_area = float(
            self.declare_parameter("warning_min_area", warning_min_area).value
        )
        declared_ramp_delay = float(self.declare_parameter("ramp_delay", rampdelay).value)
        declared_ramp_assist_duration = float(
            self.declare_parameter("ramp_assist_duration", ramp_assist_duration).value
        )
        declared_ramp_assist_bias = float(
            self.declare_parameter("ramp_assist_bias", ramp_assist_bias).value
        )
        declared_ramp_assist_speed_scale = float(
            self.declare_parameter("ramp_assist_speed_scale", ramp_assist_speed_scale).value
        )
        declared_ramp_lane_dev_threshold = float(
            self.declare_parameter("ramp_lane_dev_threshold", ramp_lane_dev_threshold).value
        )
        declared_ramp_force_right_angular_z = float(
            self.declare_parameter("ramp_force_right_angular_z", ramp_force_right_angular_z).value
        )
        declared_ramp_assist_max_angular_z = float(
            self.declare_parameter("ramp_assist_max_angular_z", ramp_assist_max_angular_z).value
        )
        declared_ramp_rearm_delay = float(
            self.declare_parameter("ramp_rearm_delay", ramp_rearm_delay).value
        )
        global t_left_note_path, t_left_candidate_frames, t_left_prepare_duration
        global t_left_commit_duration, t_left_recover_min_duration, t_left_recover_max_duration
        global t_left_prepare_linear_x, t_left_prepare_angular_z
        global t_left_commit_linear_x, t_left_commit_angular_z
        global t_left_recover_linear_x, t_left_recover_angular_z
        global t_left_error_abs_threshold, t_left_severity_threshold
        global t_left_angular_jump_threshold, t_left_fake_center_dev_abs
        global t_left_fake_center_turn_abs, t_left_enable_after_first_turn, t_left_min_run_sec
        global t_left_use_post_turn_gap
        declared_t_left_note_path = str(self.declare_parameter("t_left_note_path", t_left_note_path).value)
        declared_t_left_candidate_frames = int(
            self.declare_parameter("t_left_candidate_frames", t_left_candidate_frames).value
        )
        declared_t_left_prepare_duration = float(
            self.declare_parameter("t_left_prepare_duration", t_left_prepare_duration).value
        )
        declared_t_left_commit_duration = float(
            self.declare_parameter("t_left_commit_duration", t_left_commit_duration).value
        )
        declared_t_left_recover_min_duration = float(
            self.declare_parameter("t_left_recover_min_duration", t_left_recover_min_duration).value
        )
        declared_t_left_recover_max_duration = float(
            self.declare_parameter("t_left_recover_max_duration", t_left_recover_max_duration).value
        )
        declared_t_left_prepare_linear_x = float(
            self.declare_parameter("t_left_prepare_linear_x", t_left_prepare_linear_x).value
        )
        declared_t_left_prepare_angular_z = float(
            self.declare_parameter("t_left_prepare_angular_z", t_left_prepare_angular_z).value
        )
        declared_t_left_commit_linear_x = float(
            self.declare_parameter("t_left_commit_linear_x", t_left_commit_linear_x).value
        )
        declared_t_left_commit_angular_z = float(
            self.declare_parameter("t_left_commit_angular_z", t_left_commit_angular_z).value
        )
        declared_t_left_recover_linear_x = float(
            self.declare_parameter("t_left_recover_linear_x", t_left_recover_linear_x).value
        )
        declared_t_left_recover_angular_z = float(
            self.declare_parameter("t_left_recover_angular_z", t_left_recover_angular_z).value
        )
        declared_t_left_error_abs_threshold = float(
            self.declare_parameter("t_left_error_abs_threshold", t_left_error_abs_threshold).value
        )
        declared_t_left_severity_threshold = float(
            self.declare_parameter("t_left_severity_threshold", t_left_severity_threshold).value
        )
        declared_t_left_angular_jump_threshold = float(
            self.declare_parameter("t_left_angular_jump_threshold", t_left_angular_jump_threshold).value
        )
        declared_t_left_fake_center_dev_abs = float(
            self.declare_parameter("t_left_fake_center_dev_abs", t_left_fake_center_dev_abs).value
        )
        declared_t_left_fake_center_turn_abs = float(
            self.declare_parameter("t_left_fake_center_turn_abs", t_left_fake_center_turn_abs).value
        )
        declared_t_left_enable_after_first_turn = bool(
            self.declare_parameter("t_left_enable_after_first_turn", t_left_enable_after_first_turn).value
        )
        declared_t_left_min_run_sec = float(
            self.declare_parameter("t_left_min_run_sec", t_left_min_run_sec).value
        )
        declared_t_left_use_post_turn_gap = bool(
            self.declare_parameter("t_left_use_post_turn_gap", t_left_use_post_turn_gap).value
        )

        global cmd_pub, use_rule_input_topic, internal_memory_path, rule_input_timeout_sec
        global turn_sign_min_confidence, turn_sign_max_turn_severity
        cmd_pub = self.create_publisher(Twist, output_topic, 10)
        use_rule_input_topic = declared_use_rule_input_topic
        internal_memory_path = declared_internal_memory_path
        rule_input_timeout_sec = declared_rule_input_timeout_sec
        turn_sign_min_confidence = declared_turn_sign_min_confidence
        turn_sign_max_turn_severity = declared_turn_sign_max_turn_severity
        ramp_min_area = declared_ramp_min_area
        warning_min_area = max(0.0, declared_warning_min_area)
        rampdelay = max(0.0, declared_ramp_delay)
        ramp_assist_duration = max(0.0, declared_ramp_assist_duration)
        ramp_assist_bias = declared_ramp_assist_bias
        ramp_assist_speed_scale = max(0.05, declared_ramp_assist_speed_scale)
        ramp_lane_dev_threshold = max(0.0, declared_ramp_lane_dev_threshold)
        ramp_force_right_angular_z = -abs(declared_ramp_force_right_angular_z)
        ramp_assist_max_angular_z = max(0.1, abs(declared_ramp_assist_max_angular_z))
        ramp_rearm_delay = max(0.0, declared_ramp_rearm_delay)
        t_left_note_path = declared_t_left_note_path
        t_left_candidate_frames = max(1, declared_t_left_candidate_frames)
        t_left_prepare_duration = max(0.0, declared_t_left_prepare_duration)
        t_left_commit_duration = max(0.0, declared_t_left_commit_duration)
        t_left_recover_min_duration = max(0.0, declared_t_left_recover_min_duration)
        t_left_recover_max_duration = max(
            t_left_recover_min_duration,
            declared_t_left_recover_max_duration,
        )
        t_left_prepare_linear_x = declared_t_left_prepare_linear_x
        t_left_prepare_angular_z = declared_t_left_prepare_angular_z
        t_left_commit_linear_x = declared_t_left_commit_linear_x
        t_left_commit_angular_z = declared_t_left_commit_angular_z
        t_left_recover_linear_x = declared_t_left_recover_linear_x
        t_left_recover_angular_z = declared_t_left_recover_angular_z
        t_left_error_abs_threshold = max(1.0, declared_t_left_error_abs_threshold)
        t_left_severity_threshold = max(0.0, declared_t_left_severity_threshold)
        t_left_angular_jump_threshold = max(0.05, declared_t_left_angular_jump_threshold)
        t_left_fake_center_dev_abs = max(0.0, declared_t_left_fake_center_dev_abs)
        t_left_fake_center_turn_abs = max(0.0, declared_t_left_fake_center_turn_abs)
        t_left_enable_after_first_turn = declared_t_left_enable_after_first_turn
        t_left_min_run_sec = max(0.0, declared_t_left_min_run_sec)
        t_left_use_post_turn_gap = declared_t_left_use_post_turn_gap
        self._last_logged_rule_sign = None
        self.create_subscription(Twist, input_topic, callback, 10)

        if use_rule_input_topic:
            self.create_subscription(TrafficRuleInput, rule_input_topic, self.rule_input_callback, 10)
            self.get_logger().info(
                f"velpub using TrafficRuleInput topic: {rule_input_topic}"
            )
        else:
            self.get_logger().info(
                f"velpub using legacy internal_memory path: {internal_memory_path}"
            )

        severity_topic = str(self.declare_parameter("severity_topic", "/lane/turn_severity").value)
        self.create_subscription(Float32, severity_topic, self.severity_callback, 10)
        self.get_logger().info(f"velpub subscribed to turn_severity: {severity_topic}")
        self.get_logger().info(
            "velpub turn sign gate: "
            f"min_confidence={turn_sign_min_confidence:.2f}, "
            f"max_turn_severity={turn_sign_max_turn_severity:.2f}"
        )
        self.get_logger().info(
            "velpub ramp assist: "
            f"min_area={ramp_min_area:.5f}, delay={rampdelay:.2f}s, "
            f"duration={ramp_assist_duration:.2f}s, bias={ramp_assist_bias:.2f}, "
            f"speed_scale={ramp_assist_speed_scale:.2f}, "
            f"dev_gate={ramp_lane_dev_threshold:.1f}, "
            f"force_right={ramp_force_right_angular_z:.2f}, "
            f"max_angular_z={ramp_assist_max_angular_z:.2f}, "
            f"rearm_delay={ramp_rearm_delay:.2f}s"
        )
        self.get_logger().info(
            "velpub warning sign gate: "
            f"min_area={warning_min_area:.5f}, rearm_delay={warning_rearm_delay:.2f}s"
        )
        self.get_logger().info(
            "velpub T-left commit: "
            f"note={t_left_note_path}, frames={t_left_candidate_frames}, "
            f"prepare=({t_left_prepare_linear_x:.2f},{t_left_prepare_angular_z:.2f})/{t_left_prepare_duration:.2f}s, "
            f"commit=({t_left_commit_linear_x:.2f},{t_left_commit_angular_z:.2f})/{t_left_commit_duration:.2f}s, "
            f"recover=({t_left_recover_linear_x:.2f},{t_left_recover_angular_z:.2f})/"
            f"{t_left_recover_min_duration:.2f}-{t_left_recover_max_duration:.2f}s, "
            f"min_run={t_left_min_run_sec:.2f}s, "
            f"use_gap={t_left_use_post_turn_gap}"
        )

        enable_topic = str(self.declare_parameter("enable_sign_detection_topic", "/sign_detection/enable").value)
        self.create_subscription(Bool, enable_topic, self.enable_callback, 10)

        global startup_delay_sec
        startup_delay_sec = float(self.declare_parameter("startup_delay_sec", startup_delay_sec).value)
        self.get_logger().info(f"velpub startup delay: {startup_delay_sec}s")
        self.get_logger().info(f"velpub sign detection toggle topic: {enable_topic}")

    def rule_input_callback(self, msg: TrafficRuleInput):
        global latest_rule_sign, latest_rule_area, latest_rule_stamp
        global latest_rule_confidence, latest_rule_confirmed
        latest_rule_confirmed = bool(msg.confirmed)
        latest_rule_sign = (
            str(msg.legacy_sign_id)
            if int(msg.legacy_sign_id) >= 0 and latest_rule_confirmed
            else ""
        )
        latest_rule_area = float(msg.area_ratio)
        latest_rule_confidence = float(msg.confidence)
        latest_rule_stamp = time.time()
        debug_sign = latest_rule_sign if latest_rule_sign else "clear"
        if debug_sign != self._last_logged_rule_sign:
            self.get_logger().info(
                f"velpub received rule_input: sign={debug_sign}, "
                f"class={msg.class_name}, conf={float(msg.confidence):.3f}, "
                f"area={float(msg.area_ratio):.5f}, confirmed={bool(msg.confirmed)}"
            )
            self._last_logged_rule_sign = debug_sign

    def severity_callback(self, msg: Float32):
        global current_turn_severity, current_state, post_turn_lane_gap
        global post_turn_lane_gap_time, post_turn_lane_gap_done
        current_turn_severity = max(0.0, min(1.0, float(msg.data)))

        if not hasattr(self, '_sev_cb_logged'):
            self._sev_cb_logged = True
            print(f'severity_callback: first call, sev={current_turn_severity:.3f}, '
                  f'gap={post_turn_lane_gap}, state={current_state}')

        if post_turn_lane_gap and not post_turn_lane_gap_done:
            elapsed = time.time() - post_turn_lane_gap_time
            if current_state != STATE_NORMAL:
                print(f'severity_cb: gap active but state={current_state}, skip')
            elif elapsed < post_turn_lane_gap_delay:
                pass  # 正常等待中，不刷屏
            # else: will trigger below

        # 二次左转的计时触发在 /cmd_vel_1 主回调中执行，避免依赖 severity 话题推进状态。

    def enable_callback(self, msg: Bool):
        global sign_detection_enabled
        sign_detection_enabled = bool(msg.data)
        state_str = "ON" if sign_detection_enabled else "OFF"
        self.get_logger().info(f"sign detection {state_str}")


def main(args=None):
    rclpy.init(args=args)
    node = VelpubNode()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
