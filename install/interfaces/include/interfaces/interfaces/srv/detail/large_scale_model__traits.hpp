// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from interfaces:srv/LargeScaleModel.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__SRV__DETAIL__LARGE_SCALE_MODEL__TRAITS_HPP_
#define INTERFACES__SRV__DETAIL__LARGE_SCALE_MODEL__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "interfaces/srv/detail/large_scale_model__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace interfaces
{

namespace srv
{

inline void to_flow_style_yaml(
  const LargeScaleModel_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: request_json
  {
    out << "request_json: ";
    rosidl_generator_traits::value_to_yaml(msg.request_json, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const LargeScaleModel_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: request_json
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "request_json: ";
    rosidl_generator_traits::value_to_yaml(msg.request_json, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const LargeScaleModel_Request & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace srv

}  // namespace interfaces

namespace rosidl_generator_traits
{

[[deprecated("use interfaces::srv::to_block_style_yaml() instead")]]
inline void to_yaml(
  const interfaces::srv::LargeScaleModel_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  interfaces::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use interfaces::srv::to_yaml() instead")]]
inline std::string to_yaml(const interfaces::srv::LargeScaleModel_Request & msg)
{
  return interfaces::srv::to_yaml(msg);
}

template<>
inline const char * data_type<interfaces::srv::LargeScaleModel_Request>()
{
  return "interfaces::srv::LargeScaleModel_Request";
}

template<>
inline const char * name<interfaces::srv::LargeScaleModel_Request>()
{
  return "interfaces/srv/LargeScaleModel_Request";
}

template<>
struct has_fixed_size<interfaces::srv::LargeScaleModel_Request>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<interfaces::srv::LargeScaleModel_Request>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<interfaces::srv::LargeScaleModel_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace interfaces
{

namespace srv
{

inline void to_flow_style_yaml(
  const LargeScaleModel_Response & msg,
  std::ostream & out)
{
  out << "{";
  // member: response_json
  {
    out << "response_json: ";
    rosidl_generator_traits::value_to_yaml(msg.response_json, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const LargeScaleModel_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: response_json
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "response_json: ";
    rosidl_generator_traits::value_to_yaml(msg.response_json, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const LargeScaleModel_Response & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace srv

}  // namespace interfaces

namespace rosidl_generator_traits
{

[[deprecated("use interfaces::srv::to_block_style_yaml() instead")]]
inline void to_yaml(
  const interfaces::srv::LargeScaleModel_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  interfaces::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use interfaces::srv::to_yaml() instead")]]
inline std::string to_yaml(const interfaces::srv::LargeScaleModel_Response & msg)
{
  return interfaces::srv::to_yaml(msg);
}

template<>
inline const char * data_type<interfaces::srv::LargeScaleModel_Response>()
{
  return "interfaces::srv::LargeScaleModel_Response";
}

template<>
inline const char * name<interfaces::srv::LargeScaleModel_Response>()
{
  return "interfaces/srv/LargeScaleModel_Response";
}

template<>
struct has_fixed_size<interfaces::srv::LargeScaleModel_Response>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<interfaces::srv::LargeScaleModel_Response>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<interfaces::srv::LargeScaleModel_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<interfaces::srv::LargeScaleModel>()
{
  return "interfaces::srv::LargeScaleModel";
}

template<>
inline const char * name<interfaces::srv::LargeScaleModel>()
{
  return "interfaces/srv/LargeScaleModel";
}

template<>
struct has_fixed_size<interfaces::srv::LargeScaleModel>
  : std::integral_constant<
    bool,
    has_fixed_size<interfaces::srv::LargeScaleModel_Request>::value &&
    has_fixed_size<interfaces::srv::LargeScaleModel_Response>::value
  >
{
};

template<>
struct has_bounded_size<interfaces::srv::LargeScaleModel>
  : std::integral_constant<
    bool,
    has_bounded_size<interfaces::srv::LargeScaleModel_Request>::value &&
    has_bounded_size<interfaces::srv::LargeScaleModel_Response>::value
  >
{
};

template<>
struct is_service<interfaces::srv::LargeScaleModel>
  : std::true_type
{
};

template<>
struct is_service_request<interfaces::srv::LargeScaleModel_Request>
  : std::true_type
{
};

template<>
struct is_service_response<interfaces::srv::LargeScaleModel_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

#endif  // INTERFACES__SRV__DETAIL__LARGE_SCALE_MODEL__TRAITS_HPP_
