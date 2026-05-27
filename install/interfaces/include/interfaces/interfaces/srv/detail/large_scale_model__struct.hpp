// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from interfaces:srv/LargeScaleModel.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__SRV__DETAIL__LARGE_SCALE_MODEL__STRUCT_HPP_
#define INTERFACES__SRV__DETAIL__LARGE_SCALE_MODEL__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__interfaces__srv__LargeScaleModel_Request __attribute__((deprecated))
#else
# define DEPRECATED__interfaces__srv__LargeScaleModel_Request __declspec(deprecated)
#endif

namespace interfaces
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct LargeScaleModel_Request_
{
  using Type = LargeScaleModel_Request_<ContainerAllocator>;

  explicit LargeScaleModel_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->request_json = "";
    }
  }

  explicit LargeScaleModel_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : request_json(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->request_json = "";
    }
  }

  // field types and members
  using _request_json_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _request_json_type request_json;

  // setters for named parameter idiom
  Type & set__request_json(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->request_json = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    interfaces::srv::LargeScaleModel_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const interfaces::srv::LargeScaleModel_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<interfaces::srv::LargeScaleModel_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<interfaces::srv::LargeScaleModel_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      interfaces::srv::LargeScaleModel_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<interfaces::srv::LargeScaleModel_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      interfaces::srv::LargeScaleModel_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<interfaces::srv::LargeScaleModel_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<interfaces::srv::LargeScaleModel_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<interfaces::srv::LargeScaleModel_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__interfaces__srv__LargeScaleModel_Request
    std::shared_ptr<interfaces::srv::LargeScaleModel_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__interfaces__srv__LargeScaleModel_Request
    std::shared_ptr<interfaces::srv::LargeScaleModel_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const LargeScaleModel_Request_ & other) const
  {
    if (this->request_json != other.request_json) {
      return false;
    }
    return true;
  }
  bool operator!=(const LargeScaleModel_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct LargeScaleModel_Request_

// alias to use template instance with default allocator
using LargeScaleModel_Request =
  interfaces::srv::LargeScaleModel_Request_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace interfaces


#ifndef _WIN32
# define DEPRECATED__interfaces__srv__LargeScaleModel_Response __attribute__((deprecated))
#else
# define DEPRECATED__interfaces__srv__LargeScaleModel_Response __declspec(deprecated)
#endif

namespace interfaces
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct LargeScaleModel_Response_
{
  using Type = LargeScaleModel_Response_<ContainerAllocator>;

  explicit LargeScaleModel_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->response_json = "";
    }
  }

  explicit LargeScaleModel_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : response_json(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->response_json = "";
    }
  }

  // field types and members
  using _response_json_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _response_json_type response_json;

  // setters for named parameter idiom
  Type & set__response_json(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->response_json = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    interfaces::srv::LargeScaleModel_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const interfaces::srv::LargeScaleModel_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<interfaces::srv::LargeScaleModel_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<interfaces::srv::LargeScaleModel_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      interfaces::srv::LargeScaleModel_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<interfaces::srv::LargeScaleModel_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      interfaces::srv::LargeScaleModel_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<interfaces::srv::LargeScaleModel_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<interfaces::srv::LargeScaleModel_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<interfaces::srv::LargeScaleModel_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__interfaces__srv__LargeScaleModel_Response
    std::shared_ptr<interfaces::srv::LargeScaleModel_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__interfaces__srv__LargeScaleModel_Response
    std::shared_ptr<interfaces::srv::LargeScaleModel_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const LargeScaleModel_Response_ & other) const
  {
    if (this->response_json != other.response_json) {
      return false;
    }
    return true;
  }
  bool operator!=(const LargeScaleModel_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct LargeScaleModel_Response_

// alias to use template instance with default allocator
using LargeScaleModel_Response =
  interfaces::srv::LargeScaleModel_Response_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace interfaces

namespace interfaces
{

namespace srv
{

struct LargeScaleModel
{
  using Request = interfaces::srv::LargeScaleModel_Request;
  using Response = interfaces::srv::LargeScaleModel_Response;
};

}  // namespace srv

}  // namespace interfaces

#endif  // INTERFACES__SRV__DETAIL__LARGE_SCALE_MODEL__STRUCT_HPP_
