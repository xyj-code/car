// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from wheeltec_yolo_action:msg/CtrlData.idl
// generated code does not contain a copyright notice

#ifndef WHEELTEC_YOLO_ACTION__MSG__DETAIL__CTRL_DATA__STRUCT_H_
#define WHEELTEC_YOLO_ACTION__MSG__DETAIL__CTRL_DATA__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Struct defined in msg/CtrlData in the package wheeltec_yolo_action.
typedef struct wheeltec_yolo_action__msg__CtrlData
{
  float mask_x_left;
  float mask_x_right;
  float mask_y_top;
  float mask_y_bot;
  float center_target;
  float vel_x;
  float vel_y_p;
  float vel_y_d;
  float vel_z_p;
  float vel_z_d;
  int8_t en;
} wheeltec_yolo_action__msg__CtrlData;

// Struct for a sequence of wheeltec_yolo_action__msg__CtrlData.
typedef struct wheeltec_yolo_action__msg__CtrlData__Sequence
{
  wheeltec_yolo_action__msg__CtrlData * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} wheeltec_yolo_action__msg__CtrlData__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // WHEELTEC_YOLO_ACTION__MSG__DETAIL__CTRL_DATA__STRUCT_H_
