// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from interfaces:srv/Audio2.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__SRV__DETAIL__AUDIO2__STRUCT_H_
#define INTERFACES__SRV__DETAIL__AUDIO2__STRUCT_H_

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

/// Struct defined in srv/Audio2 in the package interfaces.
typedef struct interfaces__srv__Audio2_Request
{
  rosidl_runtime_c__String request_json;
} interfaces__srv__Audio2_Request;

// Struct for a sequence of interfaces__srv__Audio2_Request.
typedef struct interfaces__srv__Audio2_Request__Sequence
{
  interfaces__srv__Audio2_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} interfaces__srv__Audio2_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'response_json'
// already included above
// #include "rosidl_runtime_c/string.h"

/// Struct defined in srv/Audio2 in the package interfaces.
typedef struct interfaces__srv__Audio2_Response
{
  rosidl_runtime_c__String response_json;
} interfaces__srv__Audio2_Response;

// Struct for a sequence of interfaces__srv__Audio2_Response.
typedef struct interfaces__srv__Audio2_Response__Sequence
{
  interfaces__srv__Audio2_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} interfaces__srv__Audio2_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // INTERFACES__SRV__DETAIL__AUDIO2__STRUCT_H_
