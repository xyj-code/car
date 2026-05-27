// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from simple_follower:msg/Position.idl
// generated code does not contain a copyright notice

#ifndef SIMPLE_FOLLOWER__MSG__DETAIL__POSITION__BUILDER_HPP_
#define SIMPLE_FOLLOWER__MSG__DETAIL__POSITION__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "simple_follower/msg/detail/position__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace simple_follower
{

namespace msg
{

namespace builder
{

class Init_Position_distance
{
public:
  explicit Init_Position_distance(::simple_follower::msg::Position & msg)
  : msg_(msg)
  {}
  ::simple_follower::msg::Position distance(::simple_follower::msg::Position::_distance_type arg)
  {
    msg_.distance = std::move(arg);
    return std::move(msg_);
  }

private:
  ::simple_follower::msg::Position msg_;
};

class Init_Position_angle_y
{
public:
  explicit Init_Position_angle_y(::simple_follower::msg::Position & msg)
  : msg_(msg)
  {}
  Init_Position_distance angle_y(::simple_follower::msg::Position::_angle_y_type arg)
  {
    msg_.angle_y = std::move(arg);
    return Init_Position_distance(msg_);
  }

private:
  ::simple_follower::msg::Position msg_;
};

class Init_Position_angle_x
{
public:
  Init_Position_angle_x()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_Position_angle_y angle_x(::simple_follower::msg::Position::_angle_x_type arg)
  {
    msg_.angle_x = std::move(arg);
    return Init_Position_angle_y(msg_);
  }

private:
  ::simple_follower::msg::Position msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::simple_follower::msg::Position>()
{
  return simple_follower::msg::builder::Init_Position_angle_x();
}

}  // namespace simple_follower

#endif  // SIMPLE_FOLLOWER__MSG__DETAIL__POSITION__BUILDER_HPP_
