// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from interfaces:srv/Vision.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__SRV__DETAIL__VISION__TRAITS_HPP_
#define INTERFACES__SRV__DETAIL__VISION__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "interfaces/srv/detail/vision__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace interfaces
{

namespace srv
{

inline void to_flow_style_yaml(
  const Vision_Request & msg,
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
  const Vision_Request & msg,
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

inline std::string to_yaml(const Vision_Request & msg, bool use_flow_style = false)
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
  const interfaces::srv::Vision_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  interfaces::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use interfaces::srv::to_yaml() instead")]]
inline std::string to_yaml(const interfaces::srv::Vision_Request & msg)
{
  return interfaces::srv::to_yaml(msg);
}

template<>
inline const char * data_type<interfaces::srv::Vision_Request>()
{
  return "interfaces::srv::Vision_Request";
}

template<>
inline const char * name<interfaces::srv::Vision_Request>()
{
  return "interfaces/srv/Vision_Request";
}

template<>
struct has_fixed_size<interfaces::srv::Vision_Request>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<interfaces::srv::Vision_Request>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<interfaces::srv::Vision_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace interfaces
{

namespace srv
{

inline void to_flow_style_yaml(
  const Vision_Response & msg,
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
  const Vision_Response & msg,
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

inline std::string to_yaml(const Vision_Response & msg, bool use_flow_style = false)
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
  const interfaces::srv::Vision_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  interfaces::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use interfaces::srv::to_yaml() instead")]]
inline std::string to_yaml(const interfaces::srv::Vision_Response & msg)
{
  return interfaces::srv::to_yaml(msg);
}

template<>
inline const char * data_type<interfaces::srv::Vision_Response>()
{
  return "interfaces::srv::Vision_Response";
}

template<>
inline const char * name<interfaces::srv::Vision_Response>()
{
  return "interfaces/srv/Vision_Response";
}

template<>
struct has_fixed_size<interfaces::srv::Vision_Response>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<interfaces::srv::Vision_Response>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<interfaces::srv::Vision_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<interfaces::srv::Vision>()
{
  return "interfaces::srv::Vision";
}

template<>
inline const char * name<interfaces::srv::Vision>()
{
  return "interfaces/srv/Vision";
}

template<>
struct has_fixed_size<interfaces::srv::Vision>
  : std::integral_constant<
    bool,
    has_fixed_size<interfaces::srv::Vision_Request>::value &&
    has_fixed_size<interfaces::srv::Vision_Response>::value
  >
{
};

template<>
struct has_bounded_size<interfaces::srv::Vision>
  : std::integral_constant<
    bool,
    has_bounded_size<interfaces::srv::Vision_Request>::value &&
    has_bounded_size<interfaces::srv::Vision_Response>::value
  >
{
};

template<>
struct is_service<interfaces::srv::Vision>
  : std::true_type
{
};

template<>
struct is_service_request<interfaces::srv::Vision_Request>
  : std::true_type
{
};

template<>
struct is_service_response<interfaces::srv::Vision_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

#endif  // INTERFACES__SRV__DETAIL__VISION__TRAITS_HPP_
