// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from interfaces:msg/TrafficSignDetection.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__MSG__DETAIL__TRAFFIC_SIGN_DETECTION__BUILDER_HPP_
#define INTERFACES__MSG__DETAIL__TRAFFIC_SIGN_DETECTION__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "interfaces/msg/detail/traffic_sign_detection__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace interfaces
{

namespace msg
{

namespace builder
{

class Init_TrafficSignDetection_source
{
public:
  explicit Init_TrafficSignDetection_source(::interfaces::msg::TrafficSignDetection & msg)
  : msg_(msg)
  {}
  ::interfaces::msg::TrafficSignDetection source(::interfaces::msg::TrafficSignDetection::_source_type arg)
  {
    msg_.source = std::move(arg);
    return std::move(msg_);
  }

private:
  ::interfaces::msg::TrafficSignDetection msg_;
};

class Init_TrafficSignDetection_confirmed
{
public:
  explicit Init_TrafficSignDetection_confirmed(::interfaces::msg::TrafficSignDetection & msg)
  : msg_(msg)
  {}
  Init_TrafficSignDetection_source confirmed(::interfaces::msg::TrafficSignDetection::_confirmed_type arg)
  {
    msg_.confirmed = std::move(arg);
    return Init_TrafficSignDetection_source(msg_);
  }

private:
  ::interfaces::msg::TrafficSignDetection msg_;
};

class Init_TrafficSignDetection_area_ratio
{
public:
  explicit Init_TrafficSignDetection_area_ratio(::interfaces::msg::TrafficSignDetection & msg)
  : msg_(msg)
  {}
  Init_TrafficSignDetection_confirmed area_ratio(::interfaces::msg::TrafficSignDetection::_area_ratio_type arg)
  {
    msg_.area_ratio = std::move(arg);
    return Init_TrafficSignDetection_confirmed(msg_);
  }

private:
  ::interfaces::msg::TrafficSignDetection msg_;
};

class Init_TrafficSignDetection_ymax
{
public:
  explicit Init_TrafficSignDetection_ymax(::interfaces::msg::TrafficSignDetection & msg)
  : msg_(msg)
  {}
  Init_TrafficSignDetection_area_ratio ymax(::interfaces::msg::TrafficSignDetection::_ymax_type arg)
  {
    msg_.ymax = std::move(arg);
    return Init_TrafficSignDetection_area_ratio(msg_);
  }

private:
  ::interfaces::msg::TrafficSignDetection msg_;
};

class Init_TrafficSignDetection_xmax
{
public:
  explicit Init_TrafficSignDetection_xmax(::interfaces::msg::TrafficSignDetection & msg)
  : msg_(msg)
  {}
  Init_TrafficSignDetection_ymax xmax(::interfaces::msg::TrafficSignDetection::_xmax_type arg)
  {
    msg_.xmax = std::move(arg);
    return Init_TrafficSignDetection_ymax(msg_);
  }

private:
  ::interfaces::msg::TrafficSignDetection msg_;
};

class Init_TrafficSignDetection_ymin
{
public:
  explicit Init_TrafficSignDetection_ymin(::interfaces::msg::TrafficSignDetection & msg)
  : msg_(msg)
  {}
  Init_TrafficSignDetection_xmax ymin(::interfaces::msg::TrafficSignDetection::_ymin_type arg)
  {
    msg_.ymin = std::move(arg);
    return Init_TrafficSignDetection_xmax(msg_);
  }

private:
  ::interfaces::msg::TrafficSignDetection msg_;
};

class Init_TrafficSignDetection_xmin
{
public:
  explicit Init_TrafficSignDetection_xmin(::interfaces::msg::TrafficSignDetection & msg)
  : msg_(msg)
  {}
  Init_TrafficSignDetection_ymin xmin(::interfaces::msg::TrafficSignDetection::_xmin_type arg)
  {
    msg_.xmin = std::move(arg);
    return Init_TrafficSignDetection_ymin(msg_);
  }

private:
  ::interfaces::msg::TrafficSignDetection msg_;
};

class Init_TrafficSignDetection_confidence
{
public:
  explicit Init_TrafficSignDetection_confidence(::interfaces::msg::TrafficSignDetection & msg)
  : msg_(msg)
  {}
  Init_TrafficSignDetection_xmin confidence(::interfaces::msg::TrafficSignDetection::_confidence_type arg)
  {
    msg_.confidence = std::move(arg);
    return Init_TrafficSignDetection_xmin(msg_);
  }

private:
  ::interfaces::msg::TrafficSignDetection msg_;
};

class Init_TrafficSignDetection_legacy_sign_id
{
public:
  explicit Init_TrafficSignDetection_legacy_sign_id(::interfaces::msg::TrafficSignDetection & msg)
  : msg_(msg)
  {}
  Init_TrafficSignDetection_confidence legacy_sign_id(::interfaces::msg::TrafficSignDetection::_legacy_sign_id_type arg)
  {
    msg_.legacy_sign_id = std::move(arg);
    return Init_TrafficSignDetection_confidence(msg_);
  }

private:
  ::interfaces::msg::TrafficSignDetection msg_;
};

class Init_TrafficSignDetection_class_name
{
public:
  explicit Init_TrafficSignDetection_class_name(::interfaces::msg::TrafficSignDetection & msg)
  : msg_(msg)
  {}
  Init_TrafficSignDetection_legacy_sign_id class_name(::interfaces::msg::TrafficSignDetection::_class_name_type arg)
  {
    msg_.class_name = std::move(arg);
    return Init_TrafficSignDetection_legacy_sign_id(msg_);
  }

private:
  ::interfaces::msg::TrafficSignDetection msg_;
};

class Init_TrafficSignDetection_header
{
public:
  Init_TrafficSignDetection_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_TrafficSignDetection_class_name header(::interfaces::msg::TrafficSignDetection::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_TrafficSignDetection_class_name(msg_);
  }

private:
  ::interfaces::msg::TrafficSignDetection msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::interfaces::msg::TrafficSignDetection>()
{
  return interfaces::msg::builder::Init_TrafficSignDetection_header();
}

}  // namespace interfaces

#endif  // INTERFACES__MSG__DETAIL__TRAFFIC_SIGN_DETECTION__BUILDER_HPP_
