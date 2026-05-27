// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from wheeltec_yolo_action:msg/CtrlData.idl
// generated code does not contain a copyright notice

#ifndef WHEELTEC_YOLO_ACTION__MSG__DETAIL__CTRL_DATA__STRUCT_HPP_
#define WHEELTEC_YOLO_ACTION__MSG__DETAIL__CTRL_DATA__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__wheeltec_yolo_action__msg__CtrlData __attribute__((deprecated))
#else
# define DEPRECATED__wheeltec_yolo_action__msg__CtrlData __declspec(deprecated)
#endif

namespace wheeltec_yolo_action
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct CtrlData_
{
  using Type = CtrlData_<ContainerAllocator>;

  explicit CtrlData_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->mask_x_left = 0.0f;
      this->mask_x_right = 0.0f;
      this->mask_y_top = 0.0f;
      this->mask_y_bot = 0.0f;
      this->center_target = 0.0f;
      this->vel_x = 0.0f;
      this->vel_y_p = 0.0f;
      this->vel_y_d = 0.0f;
      this->vel_z_p = 0.0f;
      this->vel_z_d = 0.0f;
      this->en = 0;
    }
  }

  explicit CtrlData_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    (void)_alloc;
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->mask_x_left = 0.0f;
      this->mask_x_right = 0.0f;
      this->mask_y_top = 0.0f;
      this->mask_y_bot = 0.0f;
      this->center_target = 0.0f;
      this->vel_x = 0.0f;
      this->vel_y_p = 0.0f;
      this->vel_y_d = 0.0f;
      this->vel_z_p = 0.0f;
      this->vel_z_d = 0.0f;
      this->en = 0;
    }
  }

  // field types and members
  using _mask_x_left_type =
    float;
  _mask_x_left_type mask_x_left;
  using _mask_x_right_type =
    float;
  _mask_x_right_type mask_x_right;
  using _mask_y_top_type =
    float;
  _mask_y_top_type mask_y_top;
  using _mask_y_bot_type =
    float;
  _mask_y_bot_type mask_y_bot;
  using _center_target_type =
    float;
  _center_target_type center_target;
  using _vel_x_type =
    float;
  _vel_x_type vel_x;
  using _vel_y_p_type =
    float;
  _vel_y_p_type vel_y_p;
  using _vel_y_d_type =
    float;
  _vel_y_d_type vel_y_d;
  using _vel_z_p_type =
    float;
  _vel_z_p_type vel_z_p;
  using _vel_z_d_type =
    float;
  _vel_z_d_type vel_z_d;
  using _en_type =
    int8_t;
  _en_type en;

  // setters for named parameter idiom
  Type & set__mask_x_left(
    const float & _arg)
  {
    this->mask_x_left = _arg;
    return *this;
  }
  Type & set__mask_x_right(
    const float & _arg)
  {
    this->mask_x_right = _arg;
    return *this;
  }
  Type & set__mask_y_top(
    const float & _arg)
  {
    this->mask_y_top = _arg;
    return *this;
  }
  Type & set__mask_y_bot(
    const float & _arg)
  {
    this->mask_y_bot = _arg;
    return *this;
  }
  Type & set__center_target(
    const float & _arg)
  {
    this->center_target = _arg;
    return *this;
  }
  Type & set__vel_x(
    const float & _arg)
  {
    this->vel_x = _arg;
    return *this;
  }
  Type & set__vel_y_p(
    const float & _arg)
  {
    this->vel_y_p = _arg;
    return *this;
  }
  Type & set__vel_y_d(
    const float & _arg)
  {
    this->vel_y_d = _arg;
    return *this;
  }
  Type & set__vel_z_p(
    const float & _arg)
  {
    this->vel_z_p = _arg;
    return *this;
  }
  Type & set__vel_z_d(
    const float & _arg)
  {
    this->vel_z_d = _arg;
    return *this;
  }
  Type & set__en(
    const int8_t & _arg)
  {
    this->en = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    wheeltec_yolo_action::msg::CtrlData_<ContainerAllocator> *;
  using ConstRawPtr =
    const wheeltec_yolo_action::msg::CtrlData_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<wheeltec_yolo_action::msg::CtrlData_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<wheeltec_yolo_action::msg::CtrlData_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      wheeltec_yolo_action::msg::CtrlData_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<wheeltec_yolo_action::msg::CtrlData_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      wheeltec_yolo_action::msg::CtrlData_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<wheeltec_yolo_action::msg::CtrlData_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<wheeltec_yolo_action::msg::CtrlData_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<wheeltec_yolo_action::msg::CtrlData_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__wheeltec_yolo_action__msg__CtrlData
    std::shared_ptr<wheeltec_yolo_action::msg::CtrlData_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__wheeltec_yolo_action__msg__CtrlData
    std::shared_ptr<wheeltec_yolo_action::msg::CtrlData_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const CtrlData_ & other) const
  {
    if (this->mask_x_left != other.mask_x_left) {
      return false;
    }
    if (this->mask_x_right != other.mask_x_right) {
      return false;
    }
    if (this->mask_y_top != other.mask_y_top) {
      return false;
    }
    if (this->mask_y_bot != other.mask_y_bot) {
      return false;
    }
    if (this->center_target != other.center_target) {
      return false;
    }
    if (this->vel_x != other.vel_x) {
      return false;
    }
    if (this->vel_y_p != other.vel_y_p) {
      return false;
    }
    if (this->vel_y_d != other.vel_y_d) {
      return false;
    }
    if (this->vel_z_p != other.vel_z_p) {
      return false;
    }
    if (this->vel_z_d != other.vel_z_d) {
      return false;
    }
    if (this->en != other.en) {
      return false;
    }
    return true;
  }
  bool operator!=(const CtrlData_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct CtrlData_

// alias to use template instance with default allocator
using CtrlData =
  wheeltec_yolo_action::msg::CtrlData_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace wheeltec_yolo_action

#endif  // WHEELTEC_YOLO_ACTION__MSG__DETAIL__CTRL_DATA__STRUCT_HPP_
