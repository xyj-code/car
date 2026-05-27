// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from interfaces:action/Rot.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__ACTION__DETAIL__ROT__TRAITS_HPP_
#define INTERFACES__ACTION__DETAIL__ROT__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "interfaces/action/detail/rot__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const Rot_Goal & msg,
  std::ostream & out)
{
  out << "{";
  // member: goal_json
  {
    out << "goal_json: ";
    rosidl_generator_traits::value_to_yaml(msg.goal_json, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const Rot_Goal & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: goal_json
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "goal_json: ";
    rosidl_generator_traits::value_to_yaml(msg.goal_json, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const Rot_Goal & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace action

}  // namespace interfaces

namespace rosidl_generator_traits
{

[[deprecated("use interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const interfaces::action::Rot_Goal & msg,
  std::ostream & out, size_t indentation = 0)
{
  interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const interfaces::action::Rot_Goal & msg)
{
  return interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<interfaces::action::Rot_Goal>()
{
  return "interfaces::action::Rot_Goal";
}

template<>
inline const char * name<interfaces::action::Rot_Goal>()
{
  return "interfaces/action/Rot_Goal";
}

template<>
struct has_fixed_size<interfaces::action::Rot_Goal>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<interfaces::action::Rot_Goal>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<interfaces::action::Rot_Goal>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const Rot_Result & msg,
  std::ostream & out)
{
  out << "{";
  // member: success
  {
    out << "success: ";
    rosidl_generator_traits::value_to_yaml(msg.success, out);
    out << ", ";
  }

  // member: result_json
  {
    out << "result_json: ";
    rosidl_generator_traits::value_to_yaml(msg.result_json, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const Rot_Result & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: success
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "success: ";
    rosidl_generator_traits::value_to_yaml(msg.success, out);
    out << "\n";
  }

  // member: result_json
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "result_json: ";
    rosidl_generator_traits::value_to_yaml(msg.result_json, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const Rot_Result & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace action

}  // namespace interfaces

namespace rosidl_generator_traits
{

[[deprecated("use interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const interfaces::action::Rot_Result & msg,
  std::ostream & out, size_t indentation = 0)
{
  interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const interfaces::action::Rot_Result & msg)
{
  return interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<interfaces::action::Rot_Result>()
{
  return "interfaces::action::Rot_Result";
}

template<>
inline const char * name<interfaces::action::Rot_Result>()
{
  return "interfaces/action/Rot_Result";
}

template<>
struct has_fixed_size<interfaces::action::Rot_Result>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<interfaces::action::Rot_Result>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<interfaces::action::Rot_Result>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const Rot_Feedback & msg,
  std::ostream & out)
{
  out << "{";
  // member: feedback_json
  {
    out << "feedback_json: ";
    rosidl_generator_traits::value_to_yaml(msg.feedback_json, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const Rot_Feedback & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: feedback_json
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "feedback_json: ";
    rosidl_generator_traits::value_to_yaml(msg.feedback_json, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const Rot_Feedback & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace action

}  // namespace interfaces

namespace rosidl_generator_traits
{

[[deprecated("use interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const interfaces::action::Rot_Feedback & msg,
  std::ostream & out, size_t indentation = 0)
{
  interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const interfaces::action::Rot_Feedback & msg)
{
  return interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<interfaces::action::Rot_Feedback>()
{
  return "interfaces::action::Rot_Feedback";
}

template<>
inline const char * name<interfaces::action::Rot_Feedback>()
{
  return "interfaces/action/Rot_Feedback";
}

template<>
struct has_fixed_size<interfaces::action::Rot_Feedback>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<interfaces::action::Rot_Feedback>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<interfaces::action::Rot_Feedback>
  : std::true_type {};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'goal_id'
#include "unique_identifier_msgs/msg/detail/uuid__traits.hpp"
// Member 'goal'
#include "interfaces/action/detail/rot__traits.hpp"

namespace interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const Rot_SendGoal_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: goal_id
  {
    out << "goal_id: ";
    to_flow_style_yaml(msg.goal_id, out);
    out << ", ";
  }

  // member: goal
  {
    out << "goal: ";
    to_flow_style_yaml(msg.goal, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const Rot_SendGoal_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: goal_id
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "goal_id:\n";
    to_block_style_yaml(msg.goal_id, out, indentation + 2);
  }

  // member: goal
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "goal:\n";
    to_block_style_yaml(msg.goal, out, indentation + 2);
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const Rot_SendGoal_Request & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace action

}  // namespace interfaces

namespace rosidl_generator_traits
{

[[deprecated("use interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const interfaces::action::Rot_SendGoal_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const interfaces::action::Rot_SendGoal_Request & msg)
{
  return interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<interfaces::action::Rot_SendGoal_Request>()
{
  return "interfaces::action::Rot_SendGoal_Request";
}

template<>
inline const char * name<interfaces::action::Rot_SendGoal_Request>()
{
  return "interfaces/action/Rot_SendGoal_Request";
}

template<>
struct has_fixed_size<interfaces::action::Rot_SendGoal_Request>
  : std::integral_constant<bool, has_fixed_size<interfaces::action::Rot_Goal>::value && has_fixed_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct has_bounded_size<interfaces::action::Rot_SendGoal_Request>
  : std::integral_constant<bool, has_bounded_size<interfaces::action::Rot_Goal>::value && has_bounded_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct is_message<interfaces::action::Rot_SendGoal_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'stamp'
#include "builtin_interfaces/msg/detail/time__traits.hpp"

namespace interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const Rot_SendGoal_Response & msg,
  std::ostream & out)
{
  out << "{";
  // member: accepted
  {
    out << "accepted: ";
    rosidl_generator_traits::value_to_yaml(msg.accepted, out);
    out << ", ";
  }

  // member: stamp
  {
    out << "stamp: ";
    to_flow_style_yaml(msg.stamp, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const Rot_SendGoal_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: accepted
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "accepted: ";
    rosidl_generator_traits::value_to_yaml(msg.accepted, out);
    out << "\n";
  }

  // member: stamp
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "stamp:\n";
    to_block_style_yaml(msg.stamp, out, indentation + 2);
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const Rot_SendGoal_Response & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace action

}  // namespace interfaces

namespace rosidl_generator_traits
{

[[deprecated("use interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const interfaces::action::Rot_SendGoal_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const interfaces::action::Rot_SendGoal_Response & msg)
{
  return interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<interfaces::action::Rot_SendGoal_Response>()
{
  return "interfaces::action::Rot_SendGoal_Response";
}

template<>
inline const char * name<interfaces::action::Rot_SendGoal_Response>()
{
  return "interfaces/action/Rot_SendGoal_Response";
}

template<>
struct has_fixed_size<interfaces::action::Rot_SendGoal_Response>
  : std::integral_constant<bool, has_fixed_size<builtin_interfaces::msg::Time>::value> {};

template<>
struct has_bounded_size<interfaces::action::Rot_SendGoal_Response>
  : std::integral_constant<bool, has_bounded_size<builtin_interfaces::msg::Time>::value> {};

template<>
struct is_message<interfaces::action::Rot_SendGoal_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<interfaces::action::Rot_SendGoal>()
{
  return "interfaces::action::Rot_SendGoal";
}

template<>
inline const char * name<interfaces::action::Rot_SendGoal>()
{
  return "interfaces/action/Rot_SendGoal";
}

template<>
struct has_fixed_size<interfaces::action::Rot_SendGoal>
  : std::integral_constant<
    bool,
    has_fixed_size<interfaces::action::Rot_SendGoal_Request>::value &&
    has_fixed_size<interfaces::action::Rot_SendGoal_Response>::value
  >
{
};

template<>
struct has_bounded_size<interfaces::action::Rot_SendGoal>
  : std::integral_constant<
    bool,
    has_bounded_size<interfaces::action::Rot_SendGoal_Request>::value &&
    has_bounded_size<interfaces::action::Rot_SendGoal_Response>::value
  >
{
};

template<>
struct is_service<interfaces::action::Rot_SendGoal>
  : std::true_type
{
};

template<>
struct is_service_request<interfaces::action::Rot_SendGoal_Request>
  : std::true_type
{
};

template<>
struct is_service_response<interfaces::action::Rot_SendGoal_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__traits.hpp"

namespace interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const Rot_GetResult_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: goal_id
  {
    out << "goal_id: ";
    to_flow_style_yaml(msg.goal_id, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const Rot_GetResult_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: goal_id
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "goal_id:\n";
    to_block_style_yaml(msg.goal_id, out, indentation + 2);
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const Rot_GetResult_Request & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace action

}  // namespace interfaces

namespace rosidl_generator_traits
{

[[deprecated("use interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const interfaces::action::Rot_GetResult_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const interfaces::action::Rot_GetResult_Request & msg)
{
  return interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<interfaces::action::Rot_GetResult_Request>()
{
  return "interfaces::action::Rot_GetResult_Request";
}

template<>
inline const char * name<interfaces::action::Rot_GetResult_Request>()
{
  return "interfaces/action/Rot_GetResult_Request";
}

template<>
struct has_fixed_size<interfaces::action::Rot_GetResult_Request>
  : std::integral_constant<bool, has_fixed_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct has_bounded_size<interfaces::action::Rot_GetResult_Request>
  : std::integral_constant<bool, has_bounded_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct is_message<interfaces::action::Rot_GetResult_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'result'
// already included above
// #include "interfaces/action/detail/rot__traits.hpp"

namespace interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const Rot_GetResult_Response & msg,
  std::ostream & out)
{
  out << "{";
  // member: status
  {
    out << "status: ";
    rosidl_generator_traits::value_to_yaml(msg.status, out);
    out << ", ";
  }

  // member: result
  {
    out << "result: ";
    to_flow_style_yaml(msg.result, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const Rot_GetResult_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: status
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "status: ";
    rosidl_generator_traits::value_to_yaml(msg.status, out);
    out << "\n";
  }

  // member: result
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "result:\n";
    to_block_style_yaml(msg.result, out, indentation + 2);
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const Rot_GetResult_Response & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace action

}  // namespace interfaces

namespace rosidl_generator_traits
{

[[deprecated("use interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const interfaces::action::Rot_GetResult_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const interfaces::action::Rot_GetResult_Response & msg)
{
  return interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<interfaces::action::Rot_GetResult_Response>()
{
  return "interfaces::action::Rot_GetResult_Response";
}

template<>
inline const char * name<interfaces::action::Rot_GetResult_Response>()
{
  return "interfaces/action/Rot_GetResult_Response";
}

template<>
struct has_fixed_size<interfaces::action::Rot_GetResult_Response>
  : std::integral_constant<bool, has_fixed_size<interfaces::action::Rot_Result>::value> {};

template<>
struct has_bounded_size<interfaces::action::Rot_GetResult_Response>
  : std::integral_constant<bool, has_bounded_size<interfaces::action::Rot_Result>::value> {};

template<>
struct is_message<interfaces::action::Rot_GetResult_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<interfaces::action::Rot_GetResult>()
{
  return "interfaces::action::Rot_GetResult";
}

template<>
inline const char * name<interfaces::action::Rot_GetResult>()
{
  return "interfaces/action/Rot_GetResult";
}

template<>
struct has_fixed_size<interfaces::action::Rot_GetResult>
  : std::integral_constant<
    bool,
    has_fixed_size<interfaces::action::Rot_GetResult_Request>::value &&
    has_fixed_size<interfaces::action::Rot_GetResult_Response>::value
  >
{
};

template<>
struct has_bounded_size<interfaces::action::Rot_GetResult>
  : std::integral_constant<
    bool,
    has_bounded_size<interfaces::action::Rot_GetResult_Request>::value &&
    has_bounded_size<interfaces::action::Rot_GetResult_Response>::value
  >
{
};

template<>
struct is_service<interfaces::action::Rot_GetResult>
  : std::true_type
{
};

template<>
struct is_service_request<interfaces::action::Rot_GetResult_Request>
  : std::true_type
{
};

template<>
struct is_service_response<interfaces::action::Rot_GetResult_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__traits.hpp"
// Member 'feedback'
// already included above
// #include "interfaces/action/detail/rot__traits.hpp"

namespace interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const Rot_FeedbackMessage & msg,
  std::ostream & out)
{
  out << "{";
  // member: goal_id
  {
    out << "goal_id: ";
    to_flow_style_yaml(msg.goal_id, out);
    out << ", ";
  }

  // member: feedback
  {
    out << "feedback: ";
    to_flow_style_yaml(msg.feedback, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const Rot_FeedbackMessage & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: goal_id
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "goal_id:\n";
    to_block_style_yaml(msg.goal_id, out, indentation + 2);
  }

  // member: feedback
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "feedback:\n";
    to_block_style_yaml(msg.feedback, out, indentation + 2);
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const Rot_FeedbackMessage & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace action

}  // namespace interfaces

namespace rosidl_generator_traits
{

[[deprecated("use interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const interfaces::action::Rot_FeedbackMessage & msg,
  std::ostream & out, size_t indentation = 0)
{
  interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const interfaces::action::Rot_FeedbackMessage & msg)
{
  return interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<interfaces::action::Rot_FeedbackMessage>()
{
  return "interfaces::action::Rot_FeedbackMessage";
}

template<>
inline const char * name<interfaces::action::Rot_FeedbackMessage>()
{
  return "interfaces/action/Rot_FeedbackMessage";
}

template<>
struct has_fixed_size<interfaces::action::Rot_FeedbackMessage>
  : std::integral_constant<bool, has_fixed_size<interfaces::action::Rot_Feedback>::value && has_fixed_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct has_bounded_size<interfaces::action::Rot_FeedbackMessage>
  : std::integral_constant<bool, has_bounded_size<interfaces::action::Rot_Feedback>::value && has_bounded_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct is_message<interfaces::action::Rot_FeedbackMessage>
  : std::true_type {};

}  // namespace rosidl_generator_traits


namespace rosidl_generator_traits
{

template<>
struct is_action<interfaces::action::Rot>
  : std::true_type
{
};

template<>
struct is_action_goal<interfaces::action::Rot_Goal>
  : std::true_type
{
};

template<>
struct is_action_result<interfaces::action::Rot_Result>
  : std::true_type
{
};

template<>
struct is_action_feedback<interfaces::action::Rot_Feedback>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits


#endif  // INTERFACES__ACTION__DETAIL__ROT__TRAITS_HPP_
