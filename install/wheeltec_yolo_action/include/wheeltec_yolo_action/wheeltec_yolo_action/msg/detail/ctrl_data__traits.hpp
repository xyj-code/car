// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from wheeltec_yolo_action:msg/CtrlData.idl
// generated code does not contain a copyright notice

#ifndef WHEELTEC_YOLO_ACTION__MSG__DETAIL__CTRL_DATA__TRAITS_HPP_
#define WHEELTEC_YOLO_ACTION__MSG__DETAIL__CTRL_DATA__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "wheeltec_yolo_action/msg/detail/ctrl_data__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace wheeltec_yolo_action
{

namespace msg
{

inline void to_flow_style_yaml(
  const CtrlData & msg,
  std::ostream & out)
{
  out << "{";
  // member: mask_x_left
  {
    out << "mask_x_left: ";
    rosidl_generator_traits::value_to_yaml(msg.mask_x_left, out);
    out << ", ";
  }

  // member: mask_x_right
  {
    out << "mask_x_right: ";
    rosidl_generator_traits::value_to_yaml(msg.mask_x_right, out);
    out << ", ";
  }

  // member: mask_y_top
  {
    out << "mask_y_top: ";
    rosidl_generator_traits::value_to_yaml(msg.mask_y_top, out);
    out << ", ";
  }

  // member: mask_y_bot
  {
    out << "mask_y_bot: ";
    rosidl_generator_traits::value_to_yaml(msg.mask_y_bot, out);
    out << ", ";
  }

  // member: center_target
  {
    out << "center_target: ";
    rosidl_generator_traits::value_to_yaml(msg.center_target, out);
    out << ", ";
  }

  // member: vel_x
  {
    out << "vel_x: ";
    rosidl_generator_traits::value_to_yaml(msg.vel_x, out);
    out << ", ";
  }

  // member: vel_y_p
  {
    out << "vel_y_p: ";
    rosidl_generator_traits::value_to_yaml(msg.vel_y_p, out);
    out << ", ";
  }

  // member: vel_y_d
  {
    out << "vel_y_d: ";
    rosidl_generator_traits::value_to_yaml(msg.vel_y_d, out);
    out << ", ";
  }

  // member: vel_z_p
  {
    out << "vel_z_p: ";
    rosidl_generator_traits::value_to_yaml(msg.vel_z_p, out);
    out << ", ";
  }

  // member: vel_z_d
  {
    out << "vel_z_d: ";
    rosidl_generator_traits::value_to_yaml(msg.vel_z_d, out);
    out << ", ";
  }

  // member: en
  {
    out << "en: ";
    rosidl_generator_traits::value_to_yaml(msg.en, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const CtrlData & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: mask_x_left
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "mask_x_left: ";
    rosidl_generator_traits::value_to_yaml(msg.mask_x_left, out);
    out << "\n";
  }

  // member: mask_x_right
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "mask_x_right: ";
    rosidl_generator_traits::value_to_yaml(msg.mask_x_right, out);
    out << "\n";
  }

  // member: mask_y_top
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "mask_y_top: ";
    rosidl_generator_traits::value_to_yaml(msg.mask_y_top, out);
    out << "\n";
  }

  // member: mask_y_bot
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "mask_y_bot: ";
    rosidl_generator_traits::value_to_yaml(msg.mask_y_bot, out);
    out << "\n";
  }

  // member: center_target
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "center_target: ";
    rosidl_generator_traits::value_to_yaml(msg.center_target, out);
    out << "\n";
  }

  // member: vel_x
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "vel_x: ";
    rosidl_generator_traits::value_to_yaml(msg.vel_x, out);
    out << "\n";
  }

  // member: vel_y_p
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "vel_y_p: ";
    rosidl_generator_traits::value_to_yaml(msg.vel_y_p, out);
    out << "\n";
  }

  // member: vel_y_d
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "vel_y_d: ";
    rosidl_generator_traits::value_to_yaml(msg.vel_y_d, out);
    out << "\n";
  }

  // member: vel_z_p
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "vel_z_p: ";
    rosidl_generator_traits::value_to_yaml(msg.vel_z_p, out);
    out << "\n";
  }

  // member: vel_z_d
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "vel_z_d: ";
    rosidl_generator_traits::value_to_yaml(msg.vel_z_d, out);
    out << "\n";
  }

  // member: en
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "en: ";
    rosidl_generator_traits::value_to_yaml(msg.en, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const CtrlData & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace msg

}  // namespace wheeltec_yolo_action

namespace rosidl_generator_traits
{

[[deprecated("use wheeltec_yolo_action::msg::to_block_style_yaml() instead")]]
inline void to_yaml(
  const wheeltec_yolo_action::msg::CtrlData & msg,
  std::ostream & out, size_t indentation = 0)
{
  wheeltec_yolo_action::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use wheeltec_yolo_action::msg::to_yaml() instead")]]
inline std::string to_yaml(const wheeltec_yolo_action::msg::CtrlData & msg)
{
  return wheeltec_yolo_action::msg::to_yaml(msg);
}

template<>
inline const char * data_type<wheeltec_yolo_action::msg::CtrlData>()
{
  return "wheeltec_yolo_action::msg::CtrlData";
}

template<>
inline const char * name<wheeltec_yolo_action::msg::CtrlData>()
{
  return "wheeltec_yolo_action/msg/CtrlData";
}

template<>
struct has_fixed_size<wheeltec_yolo_action::msg::CtrlData>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<wheeltec_yolo_action::msg::CtrlData>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<wheeltec_yolo_action::msg::CtrlData>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // WHEELTEC_YOLO_ACTION__MSG__DETAIL__CTRL_DATA__TRAITS_HPP_
