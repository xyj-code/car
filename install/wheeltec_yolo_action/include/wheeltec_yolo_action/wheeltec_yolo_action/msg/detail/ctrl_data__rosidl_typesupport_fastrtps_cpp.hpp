// generated from rosidl_typesupport_fastrtps_cpp/resource/idl__rosidl_typesupport_fastrtps_cpp.hpp.em
// with input from wheeltec_yolo_action:msg/CtrlData.idl
// generated code does not contain a copyright notice

#ifndef WHEELTEC_YOLO_ACTION__MSG__DETAIL__CTRL_DATA__ROSIDL_TYPESUPPORT_FASTRTPS_CPP_HPP_
#define WHEELTEC_YOLO_ACTION__MSG__DETAIL__CTRL_DATA__ROSIDL_TYPESUPPORT_FASTRTPS_CPP_HPP_

#include "rosidl_runtime_c/message_type_support_struct.h"
#include "rosidl_typesupport_interface/macros.h"
#include "wheeltec_yolo_action/msg/rosidl_typesupport_fastrtps_cpp__visibility_control.h"
#include "wheeltec_yolo_action/msg/detail/ctrl_data__struct.hpp"

#ifndef _WIN32
# pragma GCC diagnostic push
# pragma GCC diagnostic ignored "-Wunused-parameter"
# ifdef __clang__
#  pragma clang diagnostic ignored "-Wdeprecated-register"
#  pragma clang diagnostic ignored "-Wreturn-type-c-linkage"
# endif
#endif
#ifndef _WIN32
# pragma GCC diagnostic pop
#endif

#include "fastcdr/Cdr.h"

namespace wheeltec_yolo_action
{

namespace msg
{

namespace typesupport_fastrtps_cpp
{

bool
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_wheeltec_yolo_action
cdr_serialize(
  const wheeltec_yolo_action::msg::CtrlData & ros_message,
  eprosima::fastcdr::Cdr & cdr);

bool
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_wheeltec_yolo_action
cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  wheeltec_yolo_action::msg::CtrlData & ros_message);

size_t
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_wheeltec_yolo_action
get_serialized_size(
  const wheeltec_yolo_action::msg::CtrlData & ros_message,
  size_t current_alignment);

size_t
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_wheeltec_yolo_action
max_serialized_size_CtrlData(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

}  // namespace typesupport_fastrtps_cpp

}  // namespace msg

}  // namespace wheeltec_yolo_action

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_wheeltec_yolo_action
const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, wheeltec_yolo_action, msg, CtrlData)();

#ifdef __cplusplus
}
#endif

#endif  // WHEELTEC_YOLO_ACTION__MSG__DETAIL__CTRL_DATA__ROSIDL_TYPESUPPORT_FASTRTPS_CPP_HPP_
