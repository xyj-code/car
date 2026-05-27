// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from interfaces:msg/TrafficRuleInput.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__MSG__DETAIL__TRAFFIC_RULE_INPUT__BUILDER_HPP_
#define INTERFACES__MSG__DETAIL__TRAFFIC_RULE_INPUT__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "interfaces/msg/detail/traffic_rule_input__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace interfaces
{

namespace msg
{

namespace builder
{

class Init_TrafficRuleInput_source
{
public:
  explicit Init_TrafficRuleInput_source(::interfaces::msg::TrafficRuleInput & msg)
  : msg_(msg)
  {}
  ::interfaces::msg::TrafficRuleInput source(::interfaces::msg::TrafficRuleInput::_source_type arg)
  {
    msg_.source = std::move(arg);
    return std::move(msg_);
  }

private:
  ::interfaces::msg::TrafficRuleInput msg_;
};

class Init_TrafficRuleInput_confirmed
{
public:
  explicit Init_TrafficRuleInput_confirmed(::interfaces::msg::TrafficRuleInput & msg)
  : msg_(msg)
  {}
  Init_TrafficRuleInput_source confirmed(::interfaces::msg::TrafficRuleInput::_confirmed_type arg)
  {
    msg_.confirmed = std::move(arg);
    return Init_TrafficRuleInput_source(msg_);
  }

private:
  ::interfaces::msg::TrafficRuleInput msg_;
};

class Init_TrafficRuleInput_area_ratio
{
public:
  explicit Init_TrafficRuleInput_area_ratio(::interfaces::msg::TrafficRuleInput & msg)
  : msg_(msg)
  {}
  Init_TrafficRuleInput_confirmed area_ratio(::interfaces::msg::TrafficRuleInput::_area_ratio_type arg)
  {
    msg_.area_ratio = std::move(arg);
    return Init_TrafficRuleInput_confirmed(msg_);
  }

private:
  ::interfaces::msg::TrafficRuleInput msg_;
};

class Init_TrafficRuleInput_confidence
{
public:
  explicit Init_TrafficRuleInput_confidence(::interfaces::msg::TrafficRuleInput & msg)
  : msg_(msg)
  {}
  Init_TrafficRuleInput_area_ratio confidence(::interfaces::msg::TrafficRuleInput::_confidence_type arg)
  {
    msg_.confidence = std::move(arg);
    return Init_TrafficRuleInput_area_ratio(msg_);
  }

private:
  ::interfaces::msg::TrafficRuleInput msg_;
};

class Init_TrafficRuleInput_class_name
{
public:
  explicit Init_TrafficRuleInput_class_name(::interfaces::msg::TrafficRuleInput & msg)
  : msg_(msg)
  {}
  Init_TrafficRuleInput_confidence class_name(::interfaces::msg::TrafficRuleInput::_class_name_type arg)
  {
    msg_.class_name = std::move(arg);
    return Init_TrafficRuleInput_confidence(msg_);
  }

private:
  ::interfaces::msg::TrafficRuleInput msg_;
};

class Init_TrafficRuleInput_legacy_sign_id
{
public:
  explicit Init_TrafficRuleInput_legacy_sign_id(::interfaces::msg::TrafficRuleInput & msg)
  : msg_(msg)
  {}
  Init_TrafficRuleInput_class_name legacy_sign_id(::interfaces::msg::TrafficRuleInput::_legacy_sign_id_type arg)
  {
    msg_.legacy_sign_id = std::move(arg);
    return Init_TrafficRuleInput_class_name(msg_);
  }

private:
  ::interfaces::msg::TrafficRuleInput msg_;
};

class Init_TrafficRuleInput_header
{
public:
  Init_TrafficRuleInput_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_TrafficRuleInput_legacy_sign_id header(::interfaces::msg::TrafficRuleInput::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_TrafficRuleInput_legacy_sign_id(msg_);
  }

private:
  ::interfaces::msg::TrafficRuleInput msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::interfaces::msg::TrafficRuleInput>()
{
  return interfaces::msg::builder::Init_TrafficRuleInput_header();
}

}  // namespace interfaces

#endif  // INTERFACES__MSG__DETAIL__TRAFFIC_RULE_INPUT__BUILDER_HPP_
