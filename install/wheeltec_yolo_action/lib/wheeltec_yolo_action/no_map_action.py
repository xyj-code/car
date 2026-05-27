#!/usr/bin/env python3

from dataclasses import dataclass
from typing import Optional

import rclpy
from darknet_ros_msgs.msg import BoundingBoxes
from geometry_msgs.msg import Twist
from rclpy.duration import Duration
from rclpy.node import Node


@dataclass
class Maneuver:
    phase: str
    value: float
    duration: float


class NoMapActionNode(Node):
    def __init__(self) -> None:
        super().__init__("no_map_action")
        self.declare_parameter("trigger_count", 2)
        self.declare_parameter("angular_speed", 1.0)
        self.declare_parameter("linear_speed", 0.2)
        self.declare_parameter("turn_duration_sec", 6.3)
        self.declare_parameter("move_duration_sec", 3.0)

        self.trigger_count = int(self.get_parameter("trigger_count").value)
        self.angular_speed = float(self.get_parameter("angular_speed").value)
        self.linear_speed = float(self.get_parameter("linear_speed").value)
        self.turn_duration = float(self.get_parameter("turn_duration_sec").value)
        self.move_duration = float(self.get_parameter("move_duration_sec").value)

        self.cmd_vel_pub = self.create_publisher(Twist, "/cmd_vel", 10)
        self.create_subscription(BoundingBoxes, "/darknet_ros/bounding_boxes", self.side_flag_callback, 10)
        self.create_timer(0.05, self.tick)

        self.counters = {idx: 0 for idx in range(6)}
        self.active: Optional[Maneuver] = None
        self.phase_end = self.get_clock().now()

    def side_flag_callback(self, msg: BoundingBoxes) -> None:
        if self.active is not None:
            return
        for box in msg.bounding_boxes:
            if box.probability <= 0.7 or box.id not in self.counters:
                continue
            for idx in self.counters:
                self.counters[idx] = self.counters[idx] + 1 if idx == box.id else 0
            if self.counters[box.id] > self.trigger_count:
                self.active = self.build_maneuver(box.id)
                if self.active is not None:
                    self.phase_end = self.get_clock().now() + Duration(seconds=self.active.duration)
                self.counters = {idx: 0 for idx in self.counters}
                break

    def build_maneuver(self, box_id: int) -> Optional[Maneuver]:
        if box_id == 0:
            return Maneuver("turn", self.angular_speed, self.turn_duration)
        if box_id == 5:
            return Maneuver("turn", -self.angular_speed, self.turn_duration)
        if box_id == 1:
            return Maneuver("forward_then_back", self.linear_speed, self.move_duration)
        if box_id == 3:
            return Maneuver("back_then_forward", self.linear_speed, self.move_duration)
        return None

    def publish_twist(self, linear_x: float = 0.0, angular_z: float = 0.0) -> None:
        msg = Twist()
        msg.linear.x = linear_x
        msg.angular.z = angular_z
        self.cmd_vel_pub.publish(msg)

    def tick(self) -> None:
        if self.active is None:
            return
        now = self.get_clock().now()

        if self.active.phase == "turn":
            if now < self.phase_end:
                self.publish_twist(angular_z=self.active.value)
            else:
                self.publish_twist()
                self.active = None
        elif self.active.phase == "forward_then_back":
            if now < self.phase_end:
                self.publish_twist(linear_x=self.active.value)
            else:
                self.active = Maneuver("finish_reverse", -self.active.value, self.move_duration)
                self.phase_end = now + Duration(seconds=self.active.duration)
        elif self.active.phase == "finish_reverse":
            if now < self.phase_end:
                self.publish_twist(linear_x=self.active.value)
            else:
                self.publish_twist()
                self.active = None
        elif self.active.phase == "back_then_forward":
            if now < self.phase_end:
                self.publish_twist(linear_x=-self.active.value)
            else:
                self.active = Maneuver("finish_forward", self.active.value, self.move_duration)
                self.phase_end = now + Duration(seconds=self.active.duration)
        elif self.active.phase == "finish_forward":
            if now < self.phase_end:
                self.publish_twist(linear_x=self.active.value)
            else:
                self.publish_twist()
                self.active = None


def main(args=None) -> None:
    rclpy.init(args=args)
    node = NoMapActionNode()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
