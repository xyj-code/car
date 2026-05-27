// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from wheeltec_yolo_action:msg/CtrlData.idl
// generated code does not contain a copyright notice

#ifndef WHEELTEC_YOLO_ACTION__MSG__DETAIL__CTRL_DATA__BUILDER_HPP_
#define WHEELTEC_YOLO_ACTION__MSG__DETAIL__CTRL_DATA__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "wheeltec_yolo_action/msg/detail/ctrl_data__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace wheeltec_yolo_action
{

namespace msg
{

namespace builder
{

class Init_CtrlData_en
{
public:
  explicit Init_CtrlData_en(::wheeltec_yolo_action::msg::CtrlData & msg)
  : msg_(msg)
  {}
  ::wheeltec_yolo_action::msg::CtrlData en(::wheeltec_yolo_action::msg::CtrlData::_en_type arg)
  {
    msg_.en = std::move(arg);
    return std::move(msg_);
  }

private:
  ::wheeltec_yolo_action::msg::CtrlData msg_;
};

class Init_CtrlData_vel_z_d
{
public:
  explicit Init_CtrlData_vel_z_d(::wheeltec_yolo_action::msg::CtrlData & msg)
  : msg_(msg)
  {}
  Init_CtrlData_en vel_z_d(::wheeltec_yolo_action::msg::CtrlData::_vel_z_d_type arg)
  {
    msg_.vel_z_d = std::move(arg);
    return Init_CtrlData_en(msg_);
  }

private:
  ::wheeltec_yolo_action::msg::CtrlData msg_;
};

class Init_CtrlData_vel_z_p
{
public:
  explicit Init_CtrlData_vel_z_p(::wheeltec_yolo_action::msg::CtrlData & msg)
  : msg_(msg)
  {}
  Init_CtrlData_vel_z_d vel_z_p(::wheeltec_yolo_action::msg::CtrlData::_vel_z_p_type arg)
  {
    msg_.vel_z_p = std::move(arg);
    return Init_CtrlData_vel_z_d(msg_);
  }

private:
  ::wheeltec_yolo_action::msg::CtrlData msg_;
};

class Init_CtrlData_vel_y_d
{
public:
  explicit Init_CtrlData_vel_y_d(::wheeltec_yolo_action::msg::CtrlData & msg)
  : msg_(msg)
  {}
  Init_CtrlData_vel_z_p vel_y_d(::wheeltec_yolo_action::msg::CtrlData::_vel_y_d_type arg)
  {
    msg_.vel_y_d = std::move(arg);
    return Init_CtrlData_vel_z_p(msg_);
  }

private:
  ::wheeltec_yolo_action::msg::CtrlData msg_;
};

class Init_CtrlData_vel_y_p
{
public:
  explicit Init_CtrlData_vel_y_p(::wheeltec_yolo_action::msg::CtrlData & msg)
  : msg_(msg)
  {}
  Init_CtrlData_vel_y_d vel_y_p(::wheeltec_yolo_action::msg::CtrlData::_vel_y_p_type arg)
  {
    msg_.vel_y_p = std::move(arg);
    return Init_CtrlData_vel_y_d(msg_);
  }

private:
  ::wheeltec_yolo_action::msg::CtrlData msg_;
};

class Init_CtrlData_vel_x
{
public:
  explicit Init_CtrlData_vel_x(::wheeltec_yolo_action::msg::CtrlData & msg)
  : msg_(msg)
  {}
  Init_CtrlData_vel_y_p vel_x(::wheeltec_yolo_action::msg::CtrlData::_vel_x_type arg)
  {
    msg_.vel_x = std::move(arg);
    return Init_CtrlData_vel_y_p(msg_);
  }

private:
  ::wheeltec_yolo_action::msg::CtrlData msg_;
};

class Init_CtrlData_center_target
{
public:
  explicit Init_CtrlData_center_target(::wheeltec_yolo_action::msg::CtrlData & msg)
  : msg_(msg)
  {}
  Init_CtrlData_vel_x center_target(::wheeltec_yolo_action::msg::CtrlData::_center_target_type arg)
  {
    msg_.center_target = std::move(arg);
    return Init_CtrlData_vel_x(msg_);
  }

private:
  ::wheeltec_yolo_action::msg::CtrlData msg_;
};

class Init_CtrlData_mask_y_bot
{
public:
  explicit Init_CtrlData_mask_y_bot(::wheeltec_yolo_action::msg::CtrlData & msg)
  : msg_(msg)
  {}
  Init_CtrlData_center_target mask_y_bot(::wheeltec_yolo_action::msg::CtrlData::_mask_y_bot_type arg)
  {
    msg_.mask_y_bot = std::move(arg);
    return Init_CtrlData_center_target(msg_);
  }

private:
  ::wheeltec_yolo_action::msg::CtrlData msg_;
};

class Init_CtrlData_mask_y_top
{
public:
  explicit Init_CtrlData_mask_y_top(::wheeltec_yolo_action::msg::CtrlData & msg)
  : msg_(msg)
  {}
  Init_CtrlData_mask_y_bot mask_y_top(::wheeltec_yolo_action::msg::CtrlData::_mask_y_top_type arg)
  {
    msg_.mask_y_top = std::move(arg);
    return Init_CtrlData_mask_y_bot(msg_);
  }

private:
  ::wheeltec_yolo_action::msg::CtrlData msg_;
};

class Init_CtrlData_mask_x_right
{
public:
  explicit Init_CtrlData_mask_x_right(::wheeltec_yolo_action::msg::CtrlData & msg)
  : msg_(msg)
  {}
  Init_CtrlData_mask_y_top mask_x_right(::wheeltec_yolo_action::msg::CtrlData::_mask_x_right_type arg)
  {
    msg_.mask_x_right = std::move(arg);
    return Init_CtrlData_mask_y_top(msg_);
  }

private:
  ::wheeltec_yolo_action::msg::CtrlData msg_;
};

class Init_CtrlData_mask_x_left
{
public:
  Init_CtrlData_mask_x_left()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_CtrlData_mask_x_right mask_x_left(::wheeltec_yolo_action::msg::CtrlData::_mask_x_left_type arg)
  {
    msg_.mask_x_left = std::move(arg);
    return Init_CtrlData_mask_x_right(msg_);
  }

private:
  ::wheeltec_yolo_action::msg::CtrlData msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::wheeltec_yolo_action::msg::CtrlData>()
{
  return wheeltec_yolo_action::msg::builder::Init_CtrlData_mask_x_left();
}

}  // namespace wheeltec_yolo_action

#endif  // WHEELTEC_YOLO_ACTION__MSG__DETAIL__CTRL_DATA__BUILDER_HPP_
