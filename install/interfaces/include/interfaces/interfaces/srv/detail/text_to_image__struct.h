// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from interfaces:srv/TextToImage.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__SRV__DETAIL__TEXT_TO_IMAGE__STRUCT_H_
#define INTERFACES__SRV__DETAIL__TEXT_TO_IMAGE__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'request_json'
#include "rosidl_runtime_c/string.h"

/// Struct defined in srv/TextToImage in the package interfaces.
typedef struct interfaces__srv__TextToImage_Request
{
  rosidl_runtime_c__String request_json;
} interfaces__srv__TextToImage_Request;

// Struct for a sequence of interfaces__srv__TextToImage_Request.
typedef struct interfaces__srv__TextToImage_Request__Sequence
{
  interfaces__srv__TextToImage_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} interfaces__srv__TextToImage_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'response_json'
// already included above
// #include "rosidl_runtime_c/string.h"

/// Struct defined in srv/TextToImage in the package interfaces.
typedef struct interfaces__srv__TextToImage_Response
{
  rosidl_runtime_c__String response_json;
} interfaces__srv__TextToImage_Response;

// Struct for a sequence of interfaces__srv__TextToImage_Response.
typedef struct interfaces__srv__TextToImage_Response__Sequence
{
  interfaces__srv__TextToImage_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} interfaces__srv__TextToImage_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // INTERFACES__SRV__DETAIL__TEXT_TO_IMAGE__STRUCT_H_
