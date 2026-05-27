cmake_minimum_required(VERSION 3.8)
project(wheeltec_yolo_action)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(rclpy REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(simple_follower REQUIRED)
find_package(std_msgs REQUIRED)
find_package(rosidl_default_generators REQUIRED)

rosidl_generate_interfaces(${PROJECT_NAME}
  "msg/CtrlData.msg"
  DEPENDENCIES geometry_msgs sensor_msgs std_msgs
)

install(PROGRAMS
  wheeltec_yolo_action/drive_decision_node.py
  wheeltec_yolo_action/drive_execution_node.py
  wheeltec_yolo_action/no_map_action.py
  DESTINATION lib/${PROJECT_NAME}
)

install(DIRECTORY
  launch
  config
  DESTINATION share/${PROJECT_NAME}
)

ament_export_dependencies(rosidl_default_runtime)
ament_package()
