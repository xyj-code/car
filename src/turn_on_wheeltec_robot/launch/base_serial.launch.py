from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    usart_port_name = LaunchConfiguration("usart_port_name")
    serial_baud_rate = LaunchConfiguration("serial_baud_rate")
    odom_frame_id = LaunchConfiguration("odom_frame_id")
    robot_frame_id = LaunchConfiguration("robot_frame_id")
    gyro_frame_id = LaunchConfiguration("gyro_frame_id")
    loop_rate_hz = LaunchConfiguration("loop_rate_hz")

    return LaunchDescription(
        [
            DeclareLaunchArgument("usart_port_name", default_value="/dev/ttyUSB0"),
            DeclareLaunchArgument("serial_baud_rate", default_value="115200"),
            DeclareLaunchArgument("odom_frame_id", default_value="odom_combined"),
            DeclareLaunchArgument("robot_frame_id", default_value="base_footprint"),
            DeclareLaunchArgument("gyro_frame_id", default_value="gyro_link"),
            DeclareLaunchArgument("loop_rate_hz", default_value="200"),
            Node(
                package="turn_on_wheeltec_robot",
                executable="wheeltec_robot_node",
                name="wheeltec_robot",
                output="screen",
                parameters=[
                    {
                        "usart_port_name": usart_port_name,
                        "serial_baud_rate": serial_baud_rate,
                        "odom_frame_id": odom_frame_id,
                        "robot_frame_id": robot_frame_id,
                        "gyro_frame_id": gyro_frame_id,
                        "loop_rate_hz": loop_rate_hz,
                    }
                ],
            ),
        ]
    )
