// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from interfaces:srv/TextToImage.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__SRV__DETAIL__TEXT_TO_IMAGE__BUILDER_HPP_
#define INTERFACES__SRV__DETAIL__TEXT_TO_IMAGE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "interfaces/srv/detail/text_to_image__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace interfaces
{

namespace srv
{

namespace builder
{

class Init_TextToImage_Request_request_json
{
public:
  Init_TextToImage_Request_request_json()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::interfaces::srv::TextToImage_Request request_json(::interfaces::srv::TextToImage_Request::_request_json_type arg)
  {
    msg_.request_json = std::move(arg);
    return std::move(msg_);
  }

private:
  ::interfaces::srv::TextToImage_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::interfaces::srv::TextToImage_Request>()
{
  return interfaces::srv::builder::Init_TextToImage_Request_request_json();
}

}  // namespace interfaces


namespace interfaces
{

namespace srv
{

namespace builder
{

class Init_TextToImage_Response_response_json
{
public:
  Init_TextToImage_Response_response_json()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::interfaces::srv::TextToImage_Response response_json(::interfaces::srv::TextToImage_Response::_response_json_type arg)
  {
    msg_.response_json = std::move(arg);
    return std::move(msg_);
  }

private:
  ::interfaces::srv::TextToImage_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::interfaces::srv::TextToImage_Response>()
{
  return interfaces::srv::builder::Init_TextToImage_Response_response_json();
}

}  // namespace interfaces

#endif  // INTERFACES__SRV__DETAIL__TEXT_TO_IMAGE__BUILDER_HPP_
