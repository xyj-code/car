#!/usr/bin/env python3

import cv2
import numpy as np
from cv_bridge import CvBridge
import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import Int8
from wheeltec_yolo_action.msg import CtrlData


class DriveExecutionNode(Node):
    def __init__(self) -> None:
        super().__init__("drive_execution_node")
        self.bridge = CvBridge()
        self.last_error = 0.0

        self.mask_x_left = 1.0
        self.mask_x_right = 1.0
        self.mask_y_top = 1.0
        self.mask_y_bot = 1.0
        self.center_target = 0.5
        self.vel_x = 0.0
        self.vel_y_p = 0.0
        self.vel_y_d = 0.0
        self.vel_z_p = 0.0
        self.vel_z_d = 0.0
        self.en = 0

        self.declare_parameter("show_debug", False)
        self.declare_parameter("image_topic", "/usb_cam/image_raw")
        self.declare_parameter("cmd_vel_topic", "/cmd_vel")
        self.declare_parameter("ctrl_topic", "/ctrl_data")
        self.declare_parameter("decelerate_topic", "/decelerate_data")
        self.declare_parameter("control_flag_topic", "/control_flag")

        self.show_debug = bool(self.get_parameter("show_debug").value)
        image_topic = str(self.get_parameter("image_topic").value)
        cmd_vel_topic = str(self.get_parameter("cmd_vel_topic").value)
        ctrl_topic = str(self.get_parameter("ctrl_topic").value)
        decelerate_topic = str(self.get_parameter("decelerate_topic").value)
        control_flag_topic = str(self.get_parameter("control_flag_topic").value)

        self.cmd_vel_pub = self.create_publisher(Twist, cmd_vel_topic, 10)
        self.control_flag_pub = self.create_publisher(Int8, control_flag_topic, 10)
        self.create_subscription(Image, image_topic, self.image_callback, 10)
        self.create_subscription(CtrlData, ctrl_topic, self.ctrl_callback, 10)
        self.create_subscription(Int8, decelerate_topic, self.decelerate_callback, 10)

        self.red_lower_1 = np.array([0, 50, 60], dtype=np.uint8)
        self.red_upper_1 = np.array([14, 255, 255], dtype=np.uint8)
        self.red_lower_2 = np.array([165, 50, 60], dtype=np.uint8)
        self.red_upper_2 = np.array([179, 255, 255], dtype=np.uint8)

    def ctrl_callback(self, msg: CtrlData) -> None:
        self.mask_x_left = float(msg.mask_x_left)
        self.mask_x_right = float(msg.mask_x_right)
        self.mask_y_top = float(msg.mask_y_top)
        self.mask_y_bot = float(msg.mask_y_bot)
        self.center_target = float(msg.center_target)
        self.vel_x = float(msg.vel_x)
        self.vel_y_p = float(msg.vel_y_p)
        self.vel_y_d = float(msg.vel_y_d)
        self.vel_z_p = float(msg.vel_z_p)
        self.vel_z_d = float(msg.vel_z_d)
        self.en = int(msg.en)

    def decelerate_callback(self, msg: Int8) -> None:
        self.vel_x = float(msg.data) / 100.0

    def image_callback(self, msg: Image) -> None:
        image = self.bridge.imgmsg_to_cv2(msg, desired_encoding="bgr8")
        image = cv2.resize(image, (320, 240), interpolation=cv2.INTER_AREA)
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

        mask1 = cv2.inRange(hsv, self.red_lower_1, self.red_upper_1)
        mask2 = cv2.inRange(hsv, self.red_lower_2, self.red_upper_2)
        mask = cv2.bitwise_or(mask1, mask2)

        h, w, _ = image.shape
        search_top = int(h * self.mask_y_top)
        search_bot = int(h * self.mask_y_bot)
        mask[:search_top, :] = 0
        mask[search_bot:, :] = 0
        mask[:, : int(self.mask_x_left * w)] = 0
        mask[:, int(self.mask_x_right * w) :] = 0

        twist = Twist()
        moments = cv2.moments(mask)
        if moments["m00"] > 0:
            cx = int(moments["m10"] / moments["m00"])
            cy = int(moments["m01"] / moments["m00"])
            cv2.circle(image, (cx, cy), 10, (255, 0, 255), -1)

            error = cx - (w * self.center_target)
            d_error = error - self.last_error
            twist.linear.x = self.vel_x
            twist.angular.z = -float(error) * self.vel_z_p - float(d_error) * self.vel_z_d
            twist.linear.y = float(error) * self.vel_y_p - float(d_error) * self.vel_y_d
            twist.linear.y = max(min(twist.linear.y, 0.2), -0.2)
            self.last_error = error
        else:
            self.last_error = 0.0

        if self.en > 0:
            self.cmd_vel_pub.publish(twist)

        control_flag = Int8()
        control_flag.data = 1
        self.control_flag_pub.publish(control_flag)

        if self.show_debug:
            label = {
                0: "no_line_init",
                1: "outside_left",
                2: "outside_right",
                3: "inside_left",
                4: "inside_right",
            }.get(self.en, "unknown")
            cv2.putText(mask, label, (0, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, 255, 1)
            cv2.imshow("wheeltec_yolo_action_mask", mask)
            cv2.waitKey(1)


def main(args=None) -> None:
    rclpy.init(args=args)
    node = DriveExecutionNode()
    try:
        rclpy.spin(node)
    finally:
        if node.show_debug:
            cv2.destroyAllWindows()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
