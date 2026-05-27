#!/usr/bin/env python3

import time
from typing import Optional

import cv2
from cv_bridge import CvBridge
import numpy as np
import rclpy
from darknet_ros_msgs.msg import BoundingBoxes
from geometry_msgs.msg import Twist
from rcl_interfaces.msg import SetParametersResult
from rclpy.node import Node
from sensor_msgs.msg import Image
from simple_follower.msg import Position
from std_msgs.msg import Int8
from wheeltec_yolo_action.msg import CtrlData


class DriveDecisionNode(Node):
    def __init__(self) -> None:
        super().__init__("drive_decision_node")
        self.bridge = CvBridge()
        self.last_image_msg: Optional[Image] = None

        self.side_flag = 0
        self.pos_angle_x = 0.0
        self.road_construction_flag = 0
        self.crossing_flag = 0
        self.bus_flag = 0
        self.stop_flag = 0
        self.stop_x = 0.0
        self.stop_y = 0.0
        self.last_error_x = 0.0
        self.last_error_y = 0.0
        self.control_flag = 0
        self.last_current_state = 0
        self.last_side = 0
        self.current_state = 0
        self.side = 0
        self.i = 0
        self.temp1 = 0
        self.temp2 = 0
        self.count1 = -1
        self.count2 = -1
        self.t_junction_detected = False

        self.ctrl_pub = self.create_publisher(CtrlData, "/ctrl_data", 10)
        self.decelerate_pub = self.create_publisher(Int8, "/decelerate_data", 10)
        self.line_pub = self.create_publisher(Int8, "/line_judgment", 10)
        self.cmd_vel_pub = self.create_publisher(Twist, "/cmd_vel", 10)

        self.create_subscription(Image, "/usb_cam/image_raw", self.image_callback, 10)
        self.create_subscription(Position, "/object_tracker/current_position", self.position_callback, 10)
        self.create_subscription(BoundingBoxes, "/darknet_ros/bounding_boxes", self.side_flag_callback, 10)
        self.create_subscription(Int8, "/control_flag", self.control_flag_callback, 10)

        self.declare_parameter("loop_rate_hz", 100.0)
        defaults = {
            "out_l_center_target": 0.24,
            "out_l_vel_z_p": 0.01,
            "out_l_vel_z_d": 0.001,
            "out_r_center_target": 0.75,
            "out_r_vel_z_p": 0.01,
            "out_r_vel_z_d": 0.001,
            "in_l_center_target": 0.28,
            "in_l_vel_y_p": 0.001,
            "in_l_vel_y_d": 0.003,
            "in_l_vel_z_p": 0.006,
            "in_l_vel_z_d": 0.001,
            "in_r_center_target": 0.75,
            "in_r_vel_y_p": 0.001,
            "in_r_vel_y_d": 0.003,
            "in_r_vel_z_p": 0.006,
            "in_r_vel_z_d": 0.001,
            "left_stop_xmin": 97,
            "left_stop_ymin": 239,
            "left_stop_xmax": 188,
            "left_stop_ymax": 294,
            "right_stop_xmin": 470,
            "right_stop_ymin": 267,
            "right_stop_xmax": 559,
            "right_stop_ymax": 322,
            "road_con_par_rig_min": -100,
            "road_con_par_rig_max": -80,
            "road_con_par_left_min": 80,
            "road_con_par_left_max": 100,
        }
        for name, value in defaults.items():
            self.declare_parameter(name, value)

        self.out_l_mask_x_left = 0.0
        self.out_l_mask_x_right = 0.5
        self.out_l_mask_y_top = 0.5
        self.out_l_mask_y_bot = 1.0
        self.out_l_vel_x = 0.15
        self.out_l_vel_y_p = 0.0
        self.out_l_vel_y_d = 0.0

        self.out_r_mask_x_left = 0.5
        self.out_r_mask_x_right = 1.0
        self.out_r_mask_y_top = 0.5
        self.out_r_mask_y_bot = 1.0
        self.out_r_vel_x = 0.15
        self.out_r_vel_y_p = 0.0
        self.out_r_vel_y_d = 0.0

        self.in_l_mask_x_left = 0.0
        self.in_l_mask_x_right = 0.5
        self.in_l_mask_y_top = 0.66667
        self.in_l_mask_y_bot = 1.0
        self.in_l_vel_x = 0.1

        self.in_r_mask_x_left = 0.5
        self.in_r_mask_x_right = 1.0
        self.in_r_mask_y_top = 0.66667
        self.in_r_mask_y_bot = 1.0
        self.in_r_vel_x = 0.1

        self.green_lower = np.array([40, 70, 70], dtype=np.uint8)
        self.green_upper = np.array([85, 255, 255], dtype=np.uint8)
        self.red_lower_1 = np.array([0, 70, 60], dtype=np.uint8)
        self.red_upper_1 = np.array([10, 255, 255], dtype=np.uint8)
        self.red_lower_2 = np.array([165, 70, 60], dtype=np.uint8)
        self.red_upper_2 = np.array([179, 255, 255], dtype=np.uint8)

        self.refresh_parameters()
        self.add_on_set_parameters_callback(self.on_parameter_update)

        period = 1.0 / float(self.get_parameter("loop_rate_hz").value)
        self.create_timer(period, self.control_loop)

    def refresh_parameters(self) -> None:
        self.out_l_center_target = float(self.get_parameter("out_l_center_target").value)
        self.out_l_vel_z_p = float(self.get_parameter("out_l_vel_z_p").value)
        self.out_l_vel_z_d = float(self.get_parameter("out_l_vel_z_d").value)
        self.out_r_center_target = float(self.get_parameter("out_r_center_target").value)
        self.out_r_vel_z_p = float(self.get_parameter("out_r_vel_z_p").value)
        self.out_r_vel_z_d = float(self.get_parameter("out_r_vel_z_d").value)
        self.in_l_center_target = float(self.get_parameter("in_l_center_target").value)
        self.in_l_vel_y_p = float(self.get_parameter("in_l_vel_y_p").value)
        self.in_l_vel_y_d = float(self.get_parameter("in_l_vel_y_d").value)
        self.in_l_vel_z_p = float(self.get_parameter("in_l_vel_z_p").value)
        self.in_l_vel_z_d = float(self.get_parameter("in_l_vel_z_d").value)
        self.in_r_center_target = float(self.get_parameter("in_r_center_target").value)
        self.in_r_vel_y_p = float(self.get_parameter("in_r_vel_y_p").value)
        self.in_r_vel_y_d = float(self.get_parameter("in_r_vel_y_d").value)
        self.in_r_vel_z_p = float(self.get_parameter("in_r_vel_z_p").value)
        self.in_r_vel_z_d = float(self.get_parameter("in_r_vel_z_d").value)
        self.left_stop_xmin = int(self.get_parameter("left_stop_xmin").value)
        self.left_stop_ymin = int(self.get_parameter("left_stop_ymin").value)
        self.left_stop_xmax = int(self.get_parameter("left_stop_xmax").value)
        self.left_stop_ymax = int(self.get_parameter("left_stop_ymax").value)
        self.right_stop_xmin = int(self.get_parameter("right_stop_xmin").value)
        self.right_stop_ymin = int(self.get_parameter("right_stop_ymin").value)
        self.right_stop_xmax = int(self.get_parameter("right_stop_xmax").value)
        self.right_stop_ymax = int(self.get_parameter("right_stop_ymax").value)
        self.road_con_par_rig_min = int(self.get_parameter("road_con_par_rig_min").value)
        self.road_con_par_rig_max = int(self.get_parameter("road_con_par_rig_max").value)
        self.road_con_par_left_min = int(self.get_parameter("road_con_par_left_min").value)
        self.road_con_par_left_max = int(self.get_parameter("road_con_par_left_max").value)

    def on_parameter_update(self, params):
        self.refresh_parameters()
        if self.last_current_state != 0:
            self.ctrl_pub.publish(self.build_ctrl_data(self.last_current_state, self.last_side))
        return SetParametersResult(successful=True)

    def image_callback(self, msg: Image) -> None:
        self.last_image_msg = msg

    def position_callback(self, msg: Position) -> None:
        if msg.distance < 0.4:
            self.pos_angle_x = float(msg.angle_x)

    def control_flag_callback(self, msg: Int8) -> None:
        self.control_flag = int(msg.data)

    def side_flag_callback(self, msg: BoundingBoxes) -> None:
        for box in msg.bounding_boxes:
            if box.id == 0 and box.probability > 0.6:
                if box.xmax < 320 and box.ymax > 240 and box.xmax > 30:
                    self.side_flag = 1
                elif box.xmin > 320 and box.ymax > 240 and box.xmin < 610:
                    self.side_flag = 2
            elif box.id == 1 and box.probability > 0.6:
                if box.ymax > 310 and box.xmin < 400 and box.xmax > 250:
                    self.road_construction_flag = 1
            elif box.id == 2 and box.probability > 0.4:
                if 300 < box.ymin < 400:
                    self.crossing_flag = 1
            elif box.id == 3 and box.probability > 0.6:
                if 240 < box.ymin < 420:
                    self.bus_flag = 1
            elif box.id == 4 and box.probability > 0.95:
                if box.ymin > 200 and box.ymax < 465:
                    self.stop_flag = 1
                    self.stop_x = (box.xmin + box.xmax) / 2.0
                    self.stop_y = (box.ymin + box.ymax) / 2.0

    def get_latest_bgr_image(self):
        if self.last_image_msg is None:
            return None
        image = self.bridge.imgmsg_to_cv2(self.last_image_msg, desired_encoding="bgr8")
        return cv2.resize(image, (320, 240), interpolation=cv2.INTER_AREA)

    def detect_t_junction(self) -> bool:
        image = self.get_latest_bgr_image()
        if image is None:
            return False
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, self.green_lower, self.green_upper)
        kernel = np.ones((5, 5), np.uint8)
        mask = cv2.dilate(cv2.erode(mask, kernel, iterations=1), kernel, iterations=1)
        h, _ = mask.shape
        mask[int(h / 3) :, :] = 0
        moments = cv2.moments(mask)
        return moments["m00"] > 0

    def line_judgment(self) -> int:
        image = self.get_latest_bgr_image()
        if image is None:
            return 0
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        mask1 = cv2.inRange(hsv, self.red_lower_1, self.red_upper_1)
        mask2 = cv2.inRange(hsv, self.red_lower_2, self.red_upper_2)
        mask = cv2.bitwise_or(mask1, mask2)
        h, w = mask.shape
        mask[: int(h / 2), :] = 0
        moments = cv2.moments(mask)
        cx = int(w / 2)
        if moments["m00"] > 0:
            cx = int(moments["m10"] / moments["m00"])
        return cx - int(w / 2)

    def build_ctrl_data(self, current_state: int, side: int) -> CtrlData:
        msg = CtrlData()
        if current_state == 1 and side == 1:
            msg.mask_x_left = self.out_l_mask_x_left
            msg.mask_x_right = self.out_l_mask_x_right
            msg.mask_y_top = self.out_l_mask_y_top
            msg.mask_y_bot = self.out_l_mask_y_bot
            msg.center_target = self.out_l_center_target
            msg.vel_x = self.out_l_vel_x
            msg.vel_y_p = self.out_l_vel_y_p
            msg.vel_y_d = self.out_l_vel_y_d
            msg.vel_z_p = self.out_l_vel_z_p
            msg.vel_z_d = self.out_l_vel_z_d
            msg.en = 1
        elif current_state == 1 and side == 2:
            msg.mask_x_left = self.out_r_mask_x_left
            msg.mask_x_right = self.out_r_mask_x_right
            msg.mask_y_top = self.out_r_mask_y_top
            msg.mask_y_bot = self.out_r_mask_y_bot
            msg.center_target = self.out_r_center_target
            msg.vel_x = self.out_r_vel_x
            msg.vel_y_p = self.out_r_vel_y_p
            msg.vel_y_d = self.out_r_vel_y_d
            msg.vel_z_p = self.out_r_vel_z_p
            msg.vel_z_d = self.out_r_vel_z_d
            msg.en = 2
        elif current_state == 2 and side == 1:
            msg.mask_x_left = self.in_l_mask_x_left
            msg.mask_x_right = self.in_l_mask_x_right
            msg.mask_y_top = self.in_l_mask_y_top
            msg.mask_y_bot = self.in_l_mask_y_bot
            msg.center_target = self.in_l_center_target
            msg.vel_x = self.in_l_vel_x
            msg.vel_y_p = self.in_l_vel_y_p
            msg.vel_y_d = self.in_l_vel_y_d
            msg.vel_z_p = self.in_l_vel_z_p
            msg.vel_z_d = self.in_l_vel_z_d
            msg.en = 3
        elif current_state == 2 and side == 2:
            msg.mask_x_left = self.in_r_mask_x_left
            msg.mask_x_right = self.in_r_mask_x_right
            msg.mask_y_top = self.in_r_mask_y_top
            msg.mask_y_bot = self.in_r_mask_y_bot
            msg.center_target = self.in_r_center_target
            msg.vel_x = self.in_r_vel_x
            msg.vel_y_p = self.in_r_vel_y_p
            msg.vel_y_d = self.in_r_vel_y_d
            msg.vel_z_p = self.in_r_vel_z_p
            msg.vel_z_d = self.in_r_vel_z_d
            msg.en = 4
        return msg

    def publish_state(self, current_state: int, side: int, label: str) -> None:
        self.current_state = current_state
        self.last_current_state = current_state
        self.last_side = side
        self.ctrl_pub.publish(self.build_ctrl_data(current_state, side))
        self.get_logger().info(label)

    def publish_decelerate(self, value: int) -> None:
        msg = Int8()
        msg.data = value
        self.decelerate_pub.publish(msg)

    def publish_line_value(self, value: int) -> None:
        msg = Int8()
        msg.data = int(value)
        self.line_pub.publish(msg)

    def stop_ctrl(self) -> None:
        self.ctrl_pub.publish(CtrlData())

    def control_loop(self) -> None:
        if self.control_flag != 1:
            return

        if self.current_state == 0:
            line_offset = self.line_judgment()
            self.publish_line_value(line_offset)
            if line_offset > 0:
                self.temp1 += 1
                self.temp2 = 0
                if self.temp1 > 50:
                    self.publish_state(1, 2, "out_ri")
                    self.side = 0
                    self.temp1 = 0
            elif line_offset < 0:
                self.temp2 += 1
                self.temp1 = 0
                if self.temp2 > 50:
                    self.publish_state(1, 1, "out_le")
                    self.side = 0
                    self.temp2 = 0
            else:
                self.temp1 = 0
                self.temp2 = 0
                self.side = 0
                self.current_state = 0

        elif self.current_state == 1:
            if self.crossing_flag == 1 or self.bus_flag == 1:
                self.publish_decelerate(5)
                self.crossing_flag = 0
                self.bus_flag = 0
                self.count1 = self.i
            elif self.count1 != -1:
                b = self.i + 50000 if self.count1 > self.i else self.i
                if b - self.count1 > 300:
                    self.publish_decelerate(15)
                    self.count1 = -1

            if self.stop_flag == 1:
                self.stop_ctrl()
                if self.stop_x > 320:
                    error_x = self.stop_x - ((self.right_stop_xmin + self.right_stop_xmax) / 2.0)
                    error_y = self.stop_y - ((self.right_stop_ymin + self.right_stop_ymax) / 2.0)
                else:
                    error_x = self.stop_x - ((self.left_stop_xmin + self.left_stop_xmax) / 2.0)
                    error_y = self.stop_y - ((self.left_stop_ymin + self.left_stop_ymax) / 2.0)
                d_error_x = error_x - self.last_error_x
                d_error_y = error_y - self.last_error_y
                move = Twist()
                move.linear.x = -float(error_y) * 0.0005 - float(d_error_y) * 0.0
                move.linear.y = -float(error_x) * 0.0008 - float(d_error_x) * 0.0
                if -0.01 < move.linear.x < 0.005:
                    move.linear.x = 0.0
                if -0.01 < move.linear.y < 0.005:
                    move.linear.y = 0.0
                self.cmd_vel_pub.publish(move)
                self.last_error_x = error_x
                self.last_error_y = error_y
                self.stop_flag = 0
                self.count2 = self.i
            elif self.count2 != -1:
                c = self.i + 50000 if self.count2 > self.i else self.i
                if c - self.count2 > 200:
                    self.ctrl_pub.publish(self.build_ctrl_data(self.last_current_state, self.last_side))
                    self.count2 = -1

            if self.side_flag in (1, 2):
                self.side = self.side_flag
                self.side_flag = 0

            if self.side == 1 and -2.0 < self.pos_angle_x < -1.6:
                self.publish_state(2, 1, "in_le")
                self.side = 0
                self.count1 = -1
                self.count2 = -1
                self.t_junction_detected = False
            elif self.side == 2 and 1.6 < self.pos_angle_x < 2.0:
                self.publish_state(2, 2, "in_ri")
                self.side = 0
                self.count1 = -1
                self.count2 = -1
                self.t_junction_detected = False

        elif self.current_state == 2:
            if self.road_construction_flag == 1:
                self.stop_ctrl()
                line_offset = self.line_judgment()
                move = Twist()
                if self.last_side == 1:
                    if self.road_con_par_rig_min < line_offset < self.road_con_par_rig_max:
                        self.publish_state(1, 1, "out_le")
                        self.side = 0
                        self.road_construction_flag = 0
                    else:
                        move.linear.y = 0.1
                        self.cmd_vel_pub.publish(move)
                else:
                    if self.road_con_par_left_min < line_offset < self.road_con_par_left_max:
                        self.publish_state(1, 2, "out_ri")
                        self.side = 0
                        self.road_construction_flag = 0
                    else:
                        move.linear.y = -0.1
                        self.cmd_vel_pub.publish(move)

            if self.side_flag in (1, 2):
                self.side = self.side_flag
                self.side_flag = 0
                self.t_junction_detected = self.detect_t_junction()

            if self.side == 1 and -2.0 < self.pos_angle_x < -1.6:
                self.publish_state(2, 1, "in_le")
                if self.t_junction_detected:
                    time.sleep(9)
                    self.publish_state(1, 2, "out_ri")
                self.side = 0
            elif self.side == 2 and 1.6 < self.pos_angle_x < 2.0:
                self.publish_state(2, 2, "in_ri")
                if self.t_junction_detected:
                    time.sleep(9)
                    self.publish_state(1, 1, "out_le")
                self.side = 0

        self.i += 1
        if self.i > 50000:
            self.i = 0


def main(args=None) -> None:
    rclpy.init(args=args)
    node = DriveDecisionNode()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
