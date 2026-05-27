// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from interfaces:msg/TrafficSignDetections.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__MSG__DETAIL__TRAFFIC_SIGN_DETECTIONS__BUILDER_HPP_
#define INTERFACES__MSG__DETAIL__TRAFFIC_SIGN_DETECTIONS__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "interfaces/msg/detail/traffic_sign_detections__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace interfaces
{

namespace msg
{

namespace builder
{

class Init_TrafficSignDetections_detections
{
public:
  explicit Init_TrafficSignDetections_detections(::interfaces::msg::TrafficSignDetections & msg)
  : msg_(msg)
  {}
  ::interfaces::msg::TrafficSignDetections detections(::interfaces::msg::TrafficSignDetections::_detections_type arg)
  {
    msg_.detections = std::move(arg);
    return std::move(msg_);
  }

private:
  ::interfaces::msg::TrafficSignDetections msg_;
};

class Init_TrafficSignDetections_header
{
public:
  Init_TrafficSignDetections_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_TrafficSignDetections_detections header(::interfaces::msg::TrafficSignDetections::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_TrafficSignDetections_detections(msg_);
  }

private:
  ::interfaces::msg::TrafficSignDetections msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::interfaces::msg::TrafficSignDetections>()
{
  return interfaces::msg::builder::Init_TrafficSignDetections_header();
}

}  // namespace interfaces

#endif  // INTERFACES__MSG__DETAIL__TRAFFIC_SIGN_DETECTIONS__BUILDER_HPP_
