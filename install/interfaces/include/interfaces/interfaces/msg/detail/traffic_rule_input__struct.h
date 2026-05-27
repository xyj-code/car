// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from interfaces:msg/TrafficRuleInput.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__MSG__DETAIL__TRAFFIC_RULE_INPUT__STRUCT_H_
#define INTERFACES__MSG__DETAIL__TRAFFIC_RULE_INPUT__STRUCT_H_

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

/// Struct defined in msg/TrafficRuleInput in the package interfaces.
typedef struct interfaces__msg__TrafficRuleInput
{
  std_msgs__msg__Header header;
  int32_t legacy_sign_id;
  rosidl_runtime_c__String class_name;
  float confidence;
  float area_ratio;
  bool confirmed;
  rosidl_runtime_c__String source;
} interfaces__msg__TrafficRuleInput;

// Struct for a sequence of interfaces__msg__TrafficRuleInput.
typedef struct interfaces__msg__TrafficRuleInput__Sequence
{
  interfaces__msg__TrafficRuleInput * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} interfaces__msg__TrafficRuleInput__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // INTERFACES__MSG__DETAIL__TRAFFIC_RULE_INPUT__STRUCT_H_
