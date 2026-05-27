// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from interfaces:msg/TrafficSignDetection.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__MSG__DETAIL__TRAFFIC_SIGN_DETECTION__STRUCT_H_
#define INTERFACES__MSG__DETAIL__TRAFFIC_SIGN_DETECTION__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__struct.h"
// Member 'class_name'
// Member 'source'
#include "rosidl_runtime_c/string.h"

/// Struct defined in msg/TrafficSignDetection in the package interfaces.
typedef struct interfaces__msg__TrafficSignDetection
{
  std_msgs__msg__Header header;
  rosidl_runtime_c__String class_name;
  int32_t legacy_sign_id;
  float confidence;
  int32_t xmin;
  int32_t ymin;
  int32_t xmax;
  int32_t ymax;
  float area_ratio;
  bool confirmed;
  rosidl_runtime_c__String source;
} interfaces__msg__TrafficSignDetection;

// Struct for a sequence of interfaces__msg__TrafficSignDetection.
typedef struct interfaces__msg__TrafficSignDetection__Sequence
{
  interfaces__msg__TrafficSignDetection * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} interfaces__msg__TrafficSignDetection__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // INTERFACES__MSG__DETAIL__TRAFFIC_SIGN_DETECTION__STRUCT_H_
