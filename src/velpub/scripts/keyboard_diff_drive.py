#!/usr/bin/env python3

import select
import sys
import time

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node

try:
    import termios
    import tty
except ImportError:
    termios = None
    tty = None


MOVE_KEYS = {"w", "s", "a", "d"}
COMBO_KEYS = {
    "q": ("w", "a"),
    "e": ("w", "d"),
}
OPPOSITE_KEYS = {
    "w": "s",
    "s": "w",
    "a": "d",
    "d": "a",
}

STOP_KEYS = {" ", "x"}
QUIT_KEYS = {"\x03"}


class KeyboardDiffDriveNode(Node):
    def __init__(self) -> None:
        super().__init__("keyboard_diff_drive")

        self.cmd_vel_topic = str(self.declare_parameter("cmd_vel_topic", "/cmd_vel").value)
        self.linear_speed = float(self.declare_parameter("linear_speed", 0.25).value)
        self.angular_speed = float(self.declare_parameter("angular_speed", 0.8).value)
        self.publish_hz = float(self.declare_parameter("publish_hz", 20.0).value)
        self.key_timeout = float(self.declare_parameter("key_timeout", 0.35).value)

        if termios is None or tty is None:
            raise RuntimeError("keyboard_diff_drive.py must run in a Linux terminal.")
        if not sys.stdin.isatty():
            raise RuntimeError("keyboard_diff_drive.py needs an interactive terminal.")

        self._terminal_settings = termios.tcgetattr(sys.stdin)
        tty.setcbreak(sys.stdin.fileno())

        self._active_keys = set()
        self._last_motion_key_time = 0.0
        self._last_subscriber_warn = 0.0
        self._quit_requested = False

        self.pub = self.create_publisher(Twist, self.cmd_vel_topic, 10)
        period = 1.0 / self.publish_hz if self.publish_hz > 0 else 0.05
        self.timer = self.create_timer(period, self._tick)

        self.get_logger().info(
            "Keyboard control ready: W/S forward/back, A/D turn, Q forward-left, "
            "E forward-right, Space or X stop, Ctrl+C quit."
        )
        self.get_logger().info(
            f"Publishing geometry_msgs/Twist to {self.cmd_vel_topic}; "
            f"linear={self.linear_speed:.2f} m/s angular={self.angular_speed:.2f} rad/s"
        )

    def restore_terminal(self) -> None:
        if getattr(self, "_terminal_settings", None) is not None:
            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, self._terminal_settings)
            self._terminal_settings = None

    def destroy_node(self) -> bool:
        if rclpy.ok():
            self.publish_stop()
        self.restore_terminal()
        return super().destroy_node()

    def publish_stop(self) -> None:
        if hasattr(self, "pub"):
            self.pub.publish(Twist())

    @property
    def quit_requested(self) -> bool:
        return self._quit_requested

    def _read_pending_keys(self):
        while select.select([sys.stdin], [], [], 0.0)[0]:
            yield sys.stdin.read(1).lower()

    def _clear_motion(self) -> None:
        self._active_keys.clear()
        self._last_motion_key_time = time.monotonic()

    def _press_motion_key(self, key: str) -> None:
        self._active_keys.discard(OPPOSITE_KEYS[key])
        self._active_keys.add(key)
        self._last_motion_key_time = time.monotonic()

    def _press_combo_key(self, key: str) -> None:
        for motion_key in COMBO_KEYS[key]:
            self._active_keys.discard(OPPOSITE_KEYS[motion_key])
            self._active_keys.add(motion_key)
        self._last_motion_key_time = time.monotonic()

    def _motion_scale(self) -> tuple[float, float]:
        linear_scale = 0.0
        angular_scale = 0.0

        if "w" in self._active_keys:
            linear_scale += 1.0
        if "s" in self._active_keys:
            linear_scale -= 1.0
        if "a" in self._active_keys:
            angular_scale += 1.0
        if "d" in self._active_keys:
            angular_scale -= 1.0

        return linear_scale, angular_scale

    def _tick(self) -> None:
        now = time.monotonic()

        for key in self._read_pending_keys():
            if key in QUIT_KEYS:
                self._quit_requested = True
                self._clear_motion()
            elif key in STOP_KEYS:
                self._clear_motion()
            elif key in MOVE_KEYS:
                self._press_motion_key(key)
            elif key in COMBO_KEYS:
                self._press_combo_key(key)

        if now - self._last_motion_key_time > self.key_timeout:
            self._active_keys.clear()

        linear_scale, angular_scale = self._motion_scale()
        msg = Twist()
        msg.linear.x = linear_scale * self.linear_speed
        msg.angular.z = angular_scale * self.angular_speed
        self.pub.publish(msg)

        if self.count_subscribers(self.cmd_vel_topic) == 0 and now - self._last_subscriber_warn > 5.0:
            self._last_subscriber_warn = now
            self.get_logger().warn(
                f"No subscribers on {self.cmd_vel_topic}. Start the chassis driver first."
            )

        if self._quit_requested:
            self.publish_stop()


def main(args=None) -> None:
    rclpy.init(args=args)
    node = KeyboardDiffDriveNode()
    try:
        while rclpy.ok() and not node.quit_requested:
            rclpy.spin_once(node, timeout_sec=0.1)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
