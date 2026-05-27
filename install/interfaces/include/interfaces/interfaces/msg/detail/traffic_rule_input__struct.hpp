// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from interfaces:msg/TrafficRuleInput.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__MSG__DETAIL__TRAFFIC_RULE_INPUT__STRUCT_HPP_
#define INTERFACES__MSG__DETAIL__TRAFFIC_RULE_INPUT__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__interfaces__msg__TrafficRuleInput __attribute__((deprecated))
#else
# define DEPRECATED__interfaces__msg__TrafficRuleInput __declspec(deprecated)
#endif

namespace interfaces
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct TrafficRuleInput_
{
  using Type = TrafficRuleInput_<ContainerAllocator>;

  explicit TrafficRuleInput_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->legacy_sign_id = 0l;
      this->class_name = "";
      this->confidence = 0.0f;
      this->area_ratio = 0.0f;
      this->confirmed = false;
      this->source = "";
    }
  }

  explicit TrafficRuleInput_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init),
    class_name(_alloc),
    source(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->legacy_sign_id = 0l;
      this->class_name = "";
      this->confidence = 0.0f;
      this->area_ratio = 0.0f;
      this->confirmed = false;
      this->source = "";
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _legacy_sign_id_type =
    int32_t;
  _legacy_sign_id_type legacy_sign_id;
  using _class_name_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _class_name_type class_name;
  using _confidence_type =
    float;
  _confidence_type confidence;
  using _area_ratio_type =
    float;
  _area_ratio_type area_ratio;
  using _confirmed_type =
    bool;
  _confirmed_type confirmed;
  using _source_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _source_type source;

  // setters for named parameter idiom
  Type & set__header(
    const std_msgs::msg::Header_<ContainerAllocator> & _arg)
  {
    this->header = _arg;
    return *this;
  }
  Type & set__legacy_sign_id(
    const int32_t & _arg)
  {
    this->legacy_sign_id = _arg;
    return *this;
  }
  Type & set__class_name(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->class_name = _arg;
    return *this;
  }
  Type & set__confidence(
    const float & _arg)
  {
    this->confidence = _arg;
    return *this;
  }
  Type & set__area_ratio(
    const float & _arg)
  {
    this->area_ratio = _arg;
    return *this;
  }
  Type & set__confirmed(
    const bool & _arg)
  {
    this->confirmed = _arg;
    return *this;
  }
  Type & set__source(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->source = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    interfaces::msg::TrafficRuleInput_<ContainerAllocator> *;
  using ConstRawPtr =
    const interfaces::msg::TrafficRuleInput_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<interfaces::msg::TrafficRuleInput_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<interfaces::msg::TrafficRuleInput_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      interfaces::msg::TrafficRuleInput_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<interfaces::msg::TrafficRuleInput_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      interfaces::msg::TrafficRuleInput_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<interfaces::msg::TrafficRuleInput_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<interfaces::msg::TrafficRuleInput_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<interfaces::msg::TrafficRuleInput_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__interfaces__msg__TrafficRuleInput
    std::shared_ptr<interfaces::msg::TrafficRuleInput_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__interfaces__msg__TrafficRuleInput
    std::shared_ptr<interfaces::msg::TrafficRuleInput_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const TrafficRuleInput_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->legacy_sign_id != other.legacy_sign_id) {
      return false;
    }
    if (this->class_name != other.class_name) {
      return false;
    }
    if (this->confidence != other.confidence) {
      return false;
    }
    if (this->area_ratio != other.area_ratio) {
      return false;
    }
    if (this->confirmed != other.confirmed) {
      return false;
    }
    if (this->source != other.source) {
      return false;
    }
    return true;
  }
  bool operator!=(const TrafficRuleInput_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct TrafficRuleInput_

// alias to use template instance with default allocator
using TrafficRuleInput =
  interfaces::msg::TrafficRuleInput_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace interfaces

#endif  // INTERFACES__MSG__DETAIL__TRAFFIC_RULE_INPUT__STRUCT_HPP_
