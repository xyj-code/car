from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    odom_frame_id = LaunchConfiguration("odom_frame_id")

    base_serial_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution(
                [FindPackageShare("turn_on_wheeltec_robot"), "launch", "base_serial.launch.py"]
            )
        ),
        launch_arguments={"odom_frame_id": odom_frame_id}.items(),
    )

    return LaunchDescription(
        [
            DeclareLaunchArgument("odom_frame_id", default_value="odom_combined"),
            base_serial_launch,
        ]
    )
