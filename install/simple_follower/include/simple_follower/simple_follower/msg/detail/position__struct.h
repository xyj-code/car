// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from simple_follower:msg/Position.idl
// generated code does not contain a copyright notice

#ifndef SIMPLE_FOLLOWER__MSG__DETAIL__POSITION__STRUCT_H_
#define SIMPLE_FOLLOWER__MSG__DETAIL__POSITION__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Struct defined in msg/Position in the package simple_follower.
typedef struct simple_follower__msg__Position
{
  float angle_x;
  float angle_y;
  float distance;
} simple_follower__msg__Position;

// Struct for a sequence of simple_follower__msg__Position.
typedef struct simple_follower__msg__Position__Sequence
{
  simple_follower__msg__Position * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} simple_follower__msg__Position__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // SIMPLE_FOLLOWER__MSG__DETAIL__POSITION__STRUCT_H_
