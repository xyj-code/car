#!/usr/bin/env python3
# -*- coding: utf-8 -*-1

from geometry_msgs.msg import Twist
from std_msgs.msg import Float32, Bool
import os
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
turnleft_angular_z = 1.0
turnright_angular_z  = -1.0
ramp_turnright_angular_z_2 = 0.4 # 保留兼容旧配置，当前匝道逻辑不再固定出匝道右转
turnleftdelay = 0.6 # 左转前等待时间 
turnrightdelay = 0.6 # 右转前等待时间
turnningtime = 1.8  # 转向执行时间
wait_left = 11.8 #第一次左转后等待一段时间左转一点点
wait_right = 12.5 # 出匝道后右转一点点
crosswalkdelay = 0.1 # 识别到人行道后的延迟时间
slowdelay = 1.4  # 减速前等待时间
slowspeed = 0.05  # 减速后的速度
rampdelay = 0.2  # 识别到匝道后的短暂缓冲，期间完全交给巡线
ramp_assist_duration = 2.4  # 匝道辅助持续时间；巡线仍是主控
ramp_assist_bias = -0.28  # 匝道辅助右偏角速度，负值表示向右
ramp_assist_speed_scale = 0.85  # 辅助期间轻微降速，给巡线更多修正时间
ramp_assist_max_angular_z = 2.6  # 辅助后角速度限幅，默认与巡线最大角速度接近
ramp_rearm_delay = 5.0  # 匝道辅助结束后的重触发冷却
ramp_cooldown_until = 0.0
noentrydelay = 1.0 # 识别到禁止通行标识后的延迟时间
noentry_turnningtime = 1.2 # 禁止通行的左转时间
no_entry_turnleft_angular_z = 2 # 禁止通行左转角度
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

# 新标志编号映射：
# 0右转 1左转 2人行道 3限速 4解除限速 5绿灯 6红灯 7匝道 8警告
SIGN_RIGHT = "0"
SIGN_LEFT = "1"
SIGN_CROSSWALK = "2"
SIGN_SPEED_LIMIT = "3"
SIGN_SPEED_LIMIT_END = "4"
SIGN_GREEN = "5"
SIGN_RED = "6"
SIGN_RAMP = "7"
SIGN_WARNING = "8"
SIGN_POLICE = "9"
SIGN_RED_BUCKET = "10"
SIGN_PEOPLE = None  # 新规则里 9/10 暂不接控制逻辑，旧行人停车不再由数字触发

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
startup_delay_sec = 4.0  # 收到第一个运动指令后等待秒数，期间小车不动
post_turn_lane_gap = False  # 转弯完成后进入巡线模式（忽略标志）
post_turn_lane_gap_time = 0.0  # 转弯完成的时间戳
post_turn_lane_gap_delay = 19.5  # 转弯完成后延迟19.5秒再左转
post_turn_lane_gap_done = False  # 本次是否已触发过延迟左转
post_second_turn_until = 0.0  # 第二次转弯完成后延迟识别标志的截止时间
startup_time = 0.0  # 首次收到非零速度的时间戳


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


def should_ignore_turn_sign(sign):
    global current_turn_severity, latest_rule_confidence, latest_rule_confirmed
    global use_rule_input_topic, turn_sign_min_confidence, turn_sign_max_turn_severity
    global last_ignored_turn_sign_log_time

    if sign not in (SIGN_LEFT, SIGN_RIGHT):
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
    global cmd_pub

    # 启动延迟：首次收到非零速度后等待 startup_delay_sec 秒，期间正常巡线但不处理标志
    if not sign_detection_enabled:
        if has_motion(msg_old):
            if startup_time == 0.0:
                startup_time = time.time()
                print(f'startup delay begin, waiting {startup_delay_sec}s ...')
            if time.time() - startup_time < startup_delay_sec:
                # 延迟期间正常巡线（透传），不读取标志
                if cmd_pub is not None:
                    cmd_pub.publish(msg_old)
                return
            else:
                sign_detection_enabled = True
                print('startup delay done, sign detection ON')
        else:
            if cmd_pub is not None:
                cmd_pub.publish(msg_old)
            return

    timenow = time.time()

    # 第二次转弯完成后延迟2秒再识别标志
    if post_second_turn_until > 0.0 and timenow < post_second_turn_until:
        if cmd_pub is not None:
            cmd_pub.publish(msg_old)
        return

    slowspeed = msg_old.linear.x * 0.7  # 减速速度为原速度的一半

    if current_state != STATE_PEOPLE and has_motion(msg_old):
        last_active_cmd = clone_twist(msg_old)

    # 读取标志检测结果
    sign, area = load_rule_input()

    if cmd_pub is None:
        return
    pub = cmd_pub
    msg = Twist()

    if sign == SIGN_PEOPLE and current_state != STATE_PEOPLE:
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
    global current_state, redgreenmark, leftsign, crosswalksign, slowsign, rampsign, rightsign, noentrysign, peoplesign, emergetime, time10, time   , wait_left, time3, wait_flag_sign, turn_cooldown_until, turn_seen, post_turn_lane_gap
    global ramp_cooldown_until
    temptime = time.time()

    # 弯道空缺检测阶段：纯巡线，忽略所有标志
    if post_turn_lane_gap:
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        pub.publish(msg)
        return

    if should_ignore_turn_sign(sign):
        sign = ""

    if sign != SIGN_RAMP and rampsign == 1:
        rampsign = 0
        print('ramp sign cleared, ready again')

    if sign == SIGN_RED:  # 红灯
        current_state = STATE_RED_LIGHT
        msg.linear.x = 0.0
        msg.angular.z = 0.0
        print('red pub')
    elif sign == SIGN_CROSSWALK and crosswalksign == 0 and turn_seen:  # 人行道标志（需先识别过左右转）
        crosswalksign = 1
        current_state = STATE_CROSSWALK
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        print('crosswalk_line sign')
    elif sign == SIGN_SPEED_LIMIT and slowsign == 0:  # 减速标志
        slowsign = 1
        current_state = STATE_SLOW_SIGN
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        print('slow sign')
    elif sign == SIGN_RAMP and timenow < ramp_cooldown_until:
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
    elif sign == SIGN_RAMP and rampsign == 0 and area >= ramp_min_area:  # 匝道标志
        rampsign = 1
        current_state = STATE_RAMP_ENTER
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        print(f'ramp assist sign, area={area:.5f}')
    elif sign == SIGN_RAMP and rampsign == 0:
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        print(f'ramp sign ignored, area={area:.5f} < {ramp_min_area:.5f}')
    elif sign == SIGN_WARNING and noentrysign == 0:  # 警告标志，沿用旧禁止通行左转逻辑
        noentrysign = 1
        current_state = STATE_NO_ENTRY_SIGN
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        print('warning sign, start avoid left')
    elif sign == SIGN_LEFT and leftsign == 0 and rightsign == 0 and timenow > turn_cooldown_until:  # 左转标志，立即执行
        leftsign = 1
        turn_seen = True
        current_state = STATE_LEFT_TURNING
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        print('left sign detected, turn now')
    elif sign == SIGN_RIGHT and leftsign == 0 and rightsign == 0 and timenow > turn_cooldown_until:  # 右转标志，立即执行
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
        progress = (elapsed - assist_start) / max(0.001, ramp_assist_duration)
        fade = max(0.0, 1.0 - progress)
        assist_bias = ramp_assist_bias * fade
        msg.linear.x = msg_old.linear.x * ramp_assist_speed_scale
        msg.angular.z = clamp_float(
            msg_old.angular.z + assist_bias,
            -ramp_assist_max_angular_z,
            ramp_assist_max_angular_z,
        )
        print(
            f'ramp assist lane={msg_old.angular.z:.2f}, '
            f'bias={assist_bias:.2f}, out={msg.angular.z:.2f}'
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
    if sign == SIGN_GREEN:  # 绿灯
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
    if sign == SIGN_SPEED_LIMIT_END:  # 解除减速标志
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
    global current_state, time10, noentrymark

    # 检测到禁止通行标志后的处理 
    if noentrymark == 0:
        noentrymark = 1
        time10 = timenow
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
    elif (timenow - time10) < noentrydelay:  # 禁止通行的左转前的延迟
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
        print('before no entry left')
    else:  # 延迟结束，开始左转
        current_state = STATE_NO_ENTRY_LEFT_TURNING
        noentrymark = 0  # 重置标记（临时修改）
        print('start no entry left')

    pub.publish(msg)


def handle_no_entry_left_turning_state(msg_old, msg, timenow, pub):
    global current_state, time11, noentry_turnmark, no_entry_turnleft_angular_z

    # 执行禁止通行的左转动作
    if noentry_turnmark == 0:
        noentry_turnmark = 1
        time11 = timenow
        msg.linear.x = msg_old.linear.x
        msg.angular.z = msg_old.angular.z
    elif (timenow - time11) < noentry_turnningtime:  # 正在左转
        msg.linear.x = 0.0
        msg.angular.z = no_entry_turnleft_angular_z
        print('turn no entry left')
    else:  # 左转完成，返回正常状态
        current_state = STATE_NORMAL
        noentry_turnmark = 0
        # 临时修改 
        noentrymark = 0
        

    pub.publish(msg)


def handle_people_emerge_state(msg_old, msg, sign, area, timenow, pub):
    global current_state, time12, peoplemark, state_before_people, cmd_before_people

    # 先检测到行人，进入停车态；只有行人移开后，才恢复之前状态
    if sign == SIGN_PEOPLE:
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
        global ramp_min_area, rampdelay, ramp_assist_duration, ramp_assist_bias
        global ramp_assist_speed_scale, ramp_assist_max_angular_z, ramp_rearm_delay
        declared_ramp_min_area = float(self.declare_parameter("ramp_min_area", ramp_min_area).value)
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
        declared_ramp_assist_max_angular_z = float(
            self.declare_parameter("ramp_assist_max_angular_z", ramp_assist_max_angular_z).value
        )
        declared_ramp_rearm_delay = float(
            self.declare_parameter("ramp_rearm_delay", ramp_rearm_delay).value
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
        rampdelay = max(0.0, declared_ramp_delay)
        ramp_assist_duration = max(0.0, declared_ramp_assist_duration)
        ramp_assist_bias = declared_ramp_assist_bias
        ramp_assist_speed_scale = max(0.05, declared_ramp_assist_speed_scale)
        ramp_assist_max_angular_z = max(0.1, abs(declared_ramp_assist_max_angular_z))
        ramp_rearm_delay = max(0.0, declared_ramp_rearm_delay)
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
            f"max_angular_z={ramp_assist_max_angular_z:.2f}, "
            f"rearm_delay={ramp_rearm_delay:.2f}s"
        )

        enable_topic = str(self.declare_parameter("enable_sign_detection_topic", "/sign_detection/enable").value)
        self.create_subscription(Bool, enable_topic, self.enable_callback, 10)

        global startup_delay_sec
        startup_delay_sec = float(self.declare_parameter("startup_delay_sec", 4).value)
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
        global current_turn_severity, current_state, post_turn_lane_gap, leftsign, turnmark
        global post_turn_lane_gap_time, post_turn_lane_gap_done, post_second_turn_until
        current_turn_severity = max(0.0, min(1.0, float(msg.data)))

        if not post_turn_lane_gap or post_turn_lane_gap_done or current_state != STATE_NORMAL:
            return

        elapsed = time.time() - post_turn_lane_gap_time
        if elapsed >= post_turn_lane_gap_delay:
            post_turn_lane_gap_done = True
            post_turn_lane_gap = False
            leftsign = 1
            turnmark = 0
            current_state = STATE_LEFT_TURNING
            post_second_turn_until = time.time() + 2.0  # 转完后延迟2秒再识别标志
            print(f'post-turn timer {elapsed:.1f}s, turning left')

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
