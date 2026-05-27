// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from interfaces:action/Rot.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__ACTION__DETAIL__ROT__BUILDER_HPP_
#define INTERFACES__ACTION__DETAIL__ROT__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "interfaces/action/detail/rot__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace interfaces
{

namespace action
{

namespace builder
{

class Init_Rot_Goal_goal_json
{
public:
  Init_Rot_Goal_goal_json()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::interfaces::action::Rot_Goal goal_json(::interfaces::action::Rot_Goal::_goal_json_type arg)
  {
    msg_.goal_json = std::move(arg);
    return std::move(msg_);
  }

private:
  ::interfaces::action::Rot_Goal msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::interfaces::action::Rot_Goal>()
{
  return interfaces::action::builder::Init_Rot_Goal_goal_json();
}

}  // namespace interfaces


namespace interfaces
{

namespace action
{

namespace builder
{

class Init_Rot_Result_result_json
{
public:
  explicit Init_Rot_Result_result_json(::interfaces::action::Rot_Result & msg)
  : msg_(msg)
  {}
  ::interfaces::action::Rot_Result result_json(::interfaces::action::Rot_Result::_result_json_type arg)
  {
    msg_.result_json = std::move(arg);
    return std::move(msg_);
  }

private:
  ::interfaces::action::Rot_Result msg_;
};

class Init_Rot_Result_success
{
public:
  Init_Rot_Result_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_Rot_Result_result_json success(::interfaces::action::Rot_Result::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_Rot_Result_result_json(msg_);
  }

private:
  ::interfaces::action::Rot_Result msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::interfaces::action::Rot_Result>()
{
  return interfaces::action::builder::Init_Rot_Result_success();
}

}  // namespace interfaces


namespace interfaces
{

namespace action
{

namespace builder
{

class Init_Rot_Feedback_feedback_json
{
public:
  Init_Rot_Feedback_feedback_json()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::interfaces::action::Rot_Feedback feedback_json(::interfaces::action::Rot_Feedback::_feedback_json_type arg)
  {
    msg_.feedback_json = std::move(arg);
    return std::move(msg_);
  }

private:
  ::interfaces::action::Rot_Feedback msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::interfaces::action::Rot_Feedback>()
{
  return interfaces::action::builder::Init_Rot_Feedback_feedback_json();
}

}  // namespace interfaces


namespace interfaces
{

namespace action
{

namespace builder
{

class Init_Rot_SendGoal_Request_goal
{
public:
  explicit Init_Rot_SendGoal_Request_goal(::interfaces::action::Rot_SendGoal_Request & msg)
  : msg_(msg)
  {}
  ::interfaces::action::Rot_SendGoal_Request goal(::interfaces::action::Rot_SendGoal_Request::_goal_type arg)
  {
    msg_.goal = std::move(arg);
    return std::move(msg_);
  }

private:
  ::interfaces::action::Rot_SendGoal_Request msg_;
};

class Init_Rot_SendGoal_Request_goal_id
{
public:
  Init_Rot_SendGoal_Request_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_Rot_SendGoal_Request_goal goal_id(::interfaces::action::Rot_SendGoal_Request::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return Init_Rot_SendGoal_Request_goal(msg_);
  }

private:
  ::interfaces::action::Rot_SendGoal_Request msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::interfaces::action::Rot_SendGoal_Request>()
{
  return interfaces::action::builder::Init_Rot_SendGoal_Request_goal_id();
}

}  // namespace interfaces


namespace interfaces
{

namespace action
{

namespace builder
{

class Init_Rot_SendGoal_Response_stamp
{
public:
  explicit Init_Rot_SendGoal_Response_stamp(::interfaces::action::Rot_SendGoal_Response & msg)
  : msg_(msg)
  {}
  ::interfaces::action::Rot_SendGoal_Response stamp(::interfaces::action::Rot_SendGoal_Response::_stamp_type arg)
  {
    msg_.stamp = std::move(arg);
    return std::move(msg_);
  }

private:
  ::interfaces::action::Rot_SendGoal_Response msg_;
};

class Init_Rot_SendGoal_Response_accepted
{
public:
  Init_Rot_SendGoal_Response_accepted()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_Rot_SendGoal_Response_stamp accepted(::interfaces::action::Rot_SendGoal_Response::_accepted_type arg)
  {
    msg_.accepted = std::move(arg);
    return Init_Rot_SendGoal_Response_stamp(msg_);
  }

private:
  ::interfaces::action::Rot_SendGoal_Response msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::interfaces::action::Rot_SendGoal_Response>()
{
  return interfaces::action::builder::Init_Rot_SendGoal_Response_accepted();
}

}  // namespace interfaces


namespace interfaces
{

namespace action
{

namespace builder
{

class Init_Rot_GetResult_Request_goal_id
{
public:
  Init_Rot_GetResult_Request_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::interfaces::action::Rot_GetResult_Request goal_id(::interfaces::action::Rot_GetResult_Request::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return std::move(msg_);
  }

private:
  ::interfaces::action::Rot_GetResult_Request msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::interfaces::action::Rot_GetResult_Request>()
{
  return interfaces::action::builder::Init_Rot_GetResult_Request_goal_id();
}

}  // namespace interfaces


namespace interfaces
{

namespace action
{

namespace builder
{

class Init_Rot_GetResult_Response_result
{
public:
  explicit Init_Rot_GetResult_Response_result(::interfaces::action::Rot_GetResult_Response & msg)
  : msg_(msg)
  {}
  ::interfaces::action::Rot_GetResult_Response result(::interfaces::action::Rot_GetResult_Response::_result_type arg)
  {
    msg_.result = std::move(arg);
    return std::move(msg_);
  }

private:
  ::interfaces::action::Rot_GetResult_Response msg_;
};

class Init_Rot_GetResult_Response_status
{
public:
  Init_Rot_GetResult_Response_status()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_Rot_GetResult_Response_result status(::interfaces::action::Rot_GetResult_Response::_status_type arg)
  {
    msg_.status = std::move(arg);
    return Init_Rot_GetResult_Response_result(msg_);
  }

private:
  ::interfaces::action::Rot_GetResult_Response msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::interfaces::action::Rot_GetResult_Response>()
{
  return interfaces::action::builder::Init_Rot_GetResult_Response_status();
}

}  // namespace interfaces


namespace interfaces
{

namespace action
{

namespace builder
{

class Init_Rot_FeedbackMessage_feedback
{
public:
  explicit Init_Rot_FeedbackMessage_feedback(::interfaces::action::Rot_FeedbackMessage & msg)
  : msg_(msg)
  {}
  ::interfaces::action::Rot_FeedbackMessage feedback(::interfaces::action::Rot_FeedbackMessage::_feedback_type arg)
  {
    msg_.feedback = std::move(arg);
    return std::move(msg_);
  }

private:
  ::interfaces::action::Rot_FeedbackMessage msg_;
};

class Init_Rot_FeedbackMessage_goal_id
{
public:
  Init_Rot_FeedbackMessage_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_Rot_FeedbackMessage_feedback goal_id(::interfaces::action::Rot_FeedbackMessage::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return Init_Rot_FeedbackMessage_feedback(msg_);
  }

private:
  ::interfaces::action::Rot_FeedbackMessage msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::interfaces::action::Rot_FeedbackMessage>()
{
  return interfaces::action::builder::Init_Rot_FeedbackMessage_goal_id();
}

}  // namespace interfaces

#endif  // INTERFACES__ACTION__DETAIL__ROT__BUILDER_HPP_
