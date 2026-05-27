from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    start_base = LaunchConfiguration("start_base")

    base_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution(
                [FindPackageShare("turn_on_wheeltec_robot"), "launch", "turn_on_wheeltec_robot.launch.py"]
            )
        ),
        condition=IfCondition(start_base),
    )

    dp_drive_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution(
                [FindPackageShare("wheeltec_yolo_action"), "launch", "dp_drive.launch.py"]
            )
        )
    )

    return LaunchDescription(
        [
            DeclareLaunchArgument("start_base", default_value="true"),
            base_launch,
            dp_drive_launch,
        ]
    )
