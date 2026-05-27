# velpub.py 修改说明

基于原始 `velpub.py` 源代码，针对**左转、右转、人行道**逻辑进行了以下修改。

---

## 一、左转/右转修改

### 1.1 去掉左转延迟，立即执行

**原代码：** 检测到左转标志 → 进入 `STATE_LEFT_SIGN` → 等待 `turnleftdelay`(0.6s) → 才进入 `STATE_LEFT_TURNING` 开始转。

**修改后：** 检测到左转标志 → 直接进入 `STATE_LEFT_TURNING` 立即开始转，去掉了 `STATE_LEFT_SIGN` 的延迟阶段。右转同理。

### 1.2 转弯冷却机制（防重复触发）

**问题：** 转弯完成后 YOLO 检测到的标志还未消失（adapter 有 0.75s 超时），导致转完后立刻触发第二次转弯。

**修改：** 新增 `turn_cooldown_until` 变量，转弯完成后设置 2.5 秒冷却期，冷却期内忽略左转/右转标志。

### 1.3 转弯完成后重置 leftsign

**原代码：** 左转完成后 `leftsign` 不重置，导致 `wait_left`(11.8s) 机制在之后触发额外左转。

**修改：** 左转完成时重置 `leftsign = 0` 和 `wait_flag_sign = 0`。

### 1.4 第二次左转（定时触发）

**功能：** 第一次左转完成后，纯巡线行驶一段时间后自动执行第二次左转。

**流程：**
```
第1次左转（标志触发）
  → 转完 → 进入巡线模式（忽略所有标志）
  → 延迟 19.5 秒 → 第2次左转（定时触发）
  → 转完 → 延迟 2 秒 → 恢复正常标志检测
```

通过 `severity_callback` 监听 `/lane/turn_severity` 话题，延迟时间到后直接设置 `STATE_LEFT_TURNING`。

---

## 二、人行道修改

### 2.1 人行道需先识别过左右转才触发

**原代码：** 人行道标志随时可触发。

**修改：** 新增 `turn_seen` 标志，只有左转或右转标志被识别过之后，人行道才生效。

### 2.2 巡线模式下忽略人行道

第一次左转后进入巡线模式（`post_turn_lane_gap = True`）时，所有人行道标志被忽略，直到第二次左转完成。

---

## 三、新增启动延迟

**功能：** 收到第一个运动指令后等待 4 秒，期间正常巡线但不处理任何标志。

**目的：** 防止启动阶段误触标志响应。

---

## 四、新增 ROS2 订阅

| 话题 | 类型 | 用途 |
|------|------|------|
| `/lane/turn_severity` | `Float32` | 监听巡线转弯强度，用于第二次左转定时触发 |（废案）
| `/sign_detection/enable` | `Bool` | 外部控制标志检测开关 |

---

## 五、可调参数一览

### 启动参数

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `startup_delay_sec` | 4.0 | 启动后等待秒数，期间不处理标志 |

### 转弯参数

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `turnleft_angular_z` | 1.0 | 左转角速度 (rad/s) |
| `turnright_angular_z` | -1.0 | 右转角速度 (rad/s) |
| `turnningtime` | 1.8 | 左/右转执行时间 (秒) |
| `turnleftdelay` | 0.6 | 左转前等待时间 (已跳过，保留兼容) |
| `turnrightdelay` | 0.6 | 右转前等待时间 (已跳过，保留兼容) |
| 冷却时间 | 2.5s | 转弯完成后冷却时间（代码中硬编码） |

### 第二次左转参数

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `post_turn_lane_gap_delay` | 19.5 | 第1次左转后延迟几秒执行第2次左转 |
| 第二次转弯后延迟 | 2.0s | 第2次左转完成后延迟几秒再识别标志（代码中硬编码） |

### 人行道参数

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `crosswalkdelay` | 0.1 | 识别到人行道后的延迟时间 (秒) |
| 停车时间 | 4.0s | 人行道前停止时间（代码中硬编码） |


### wait_left 机制

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `wait_left` | 11.8 | 第一次左转后等待时间 (秒) |

> 注：`wait_left` 机制在当前代码中被冷却机制覆盖，实际不会触发。

---

## 六、状态流转说明

| 状态 | 值 | 说明 |
|------|-----|------|
| STATE_NORMAL | 0 | 正常行驶，透传巡线速度 * 1.2 |
| STATE_RED_LIGHT | 1 | 红灯停车，等待绿灯 (sign='3') |
| STATE_GREEN_LIGHT | 2 | 绿灯，立即回到正常 |
| STATE_LEFT_TURNING | 4 | 正在左转，执行 `turnningtime` 秒 |
| STATE_CROSSWALK | 5 | 人行道停车 4 秒 |
| STATE_SLOW_SIGN | 6 | 检测到减速标志 |
| STATE_SLOWING | 7 | 减速行驶 24 秒 |
| STATE_RAMP_ENTER | 8 | 进入匝道 |
| STATE_RIGHT_TURNING | 11 | 正在右转 |
| STATE_NO_ENTRY_SIGN | 12 | 检测到禁止通行 |
| STATE_NO_ENTRY_LEFT_TURNING | 13 | 禁止通行左转 |
| STATE_PEOPLE | 14 | 行人检测停车（最高优先级） |

## 七、启动指令顺序
ros2 launch turn_on_wheeltec_robot turn_on_wheeltec_robot.launch.py
ros2 launch velpub detect_line.launch.py
ros2 launch velpub yolov8_to_velpub.launch.py show_debug:=false
ros2 launch velpub AIcar_move.launch.py cmd_vel_topic:=/cmd_vel_1
> 注：`ros2 launch velpub AIcar_move.launch.py cmd_vel_topic:=/cmd_vel_1` 放在最后即可，此命令已开启则开始4s计时