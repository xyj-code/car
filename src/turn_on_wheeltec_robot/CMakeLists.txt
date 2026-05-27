cmake_minimum_required(VERSION 3.8)
project(turn_on_wheeltec_robot)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic -g)
endif()

find_package(ament_cmake REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(nav_msgs REQUIRED)
find_package(rclcpp REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(std_msgs REQUIRED)
find_package(tf2 REQUIRED)
find_package(tf2_geometry_msgs REQUIRED)

add_executable(wheeltec_robot_node
  src/wheeltec_robot.cpp
  src/Quaternion_Solution.cpp
)
target_include_directories(wheeltec_robot_node PRIVATE include)
ament_target_dependencies(wheeltec_robot_node
  geometry_msgs
  nav_msgs
  rclcpp
  sensor_msgs
  std_msgs
  tf2
  tf2_geometry_msgs
)

install(TARGETS
  wheeltec_robot_node
  DESTINATION lib/${PROJECT_NAME}
)

install(PROGRAMS
  scripts/wheeltec_udev.sh
  DESTINATION share/${PROJECT_NAME}/scripts
)

install(DIRECTORY
  launch
  map
  params_costmap_car
  params_costmap_common
  params_nav_common
  urdf
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
