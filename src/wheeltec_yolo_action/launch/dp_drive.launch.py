from launch import LaunchDescription
from launch.substitutions import PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    config = PathJoinSubstitution(
        [FindPackageShare("wheeltec_yolo_action"), "config", "dp_drive.yaml"]
    )

    return LaunchDescription(
        [
            Node(
                package="wheeltec_yolo_action",
                executable="drive_decision_node.py",
                name="drive_decision_node",
                output="screen",
                parameters=[config],
            ),
            Node(
                package="wheeltec_yolo_action",
                executable="drive_execution_node.py",
                name="drive_execution_node",
                output="screen",
                parameters=[config],
            ),
        ]
    )
