// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from interfaces:action/Rot.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__ACTION__DETAIL__ROT__STRUCT_H_
#define INTERFACES__ACTION__DETAIL__ROT__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'goal_json'
#include "rosidl_runtime_c/string.h"

/// Struct defined in action/Rot in the package interfaces.
typedef struct interfaces__action__Rot_Goal
{
  rosidl_runtime_c__String goal_json;
} interfaces__action__Rot_Goal;

// Struct for a sequence of interfaces__action__Rot_Goal.
typedef struct interfaces__action__Rot_Goal__Sequence
{
  interfaces__action__Rot_Goal * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} interfaces__action__Rot_Goal__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'result_json'
// already included above
// #include "rosidl_runtime_c/string.h"

/// Struct defined in action/Rot in the package interfaces.
typedef struct interfaces__action__Rot_Result
{
  bool success;
  rosidl_runtime_c__String result_json;
} interfaces__action__Rot_Result;

// Struct for a sequence of interfaces__action__Rot_Result.
typedef struct interfaces__action__Rot_Result__Sequence
{
  interfaces__action__Rot_Result * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} interfaces__action__Rot_Result__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'feedback_json'
// already included above
// #include "rosidl_runtime_c/string.h"

/// Struct defined in action/Rot in the package interfaces.
typedef struct interfaces__action__Rot_Feedback
{
  rosidl_runtime_c__String feedback_json;
} interfaces__action__Rot_Feedback;

// Struct for a sequence of interfaces__action__Rot_Feedback.
typedef struct interfaces__action__Rot_Feedback__Sequence
{
  interfaces__action__Rot_Feedback * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} interfaces__action__Rot_Feedback__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
#include "unique_identifier_msgs/msg/detail/uuid__struct.h"
// Member 'goal'
#include "interfaces/action/detail/rot__struct.h"

/// Struct defined in action/Rot in the package interfaces.
typedef struct interfaces__action__Rot_SendGoal_Request
{
  unique_identifier_msgs__msg__UUID goal_id;
  interfaces__action__Rot_Goal goal;
} interfaces__action__Rot_SendGoal_Request;

// Struct for a sequence of interfaces__action__Rot_SendGoal_Request.
typedef struct interfaces__action__Rot_SendGoal_Request__Sequence
{
  interfaces__action__Rot_SendGoal_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} interfaces__action__Rot_SendGoal_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'stamp'
#include "builtin_interfaces/msg/detail/time__struct.h"

/// Struct defined in action/Rot in the package interfaces.
typedef struct interfaces__action__Rot_SendGoal_Response
{
  bool accepted;
  builtin_interfaces__msg__Time stamp;
} interfaces__action__Rot_SendGoal_Response;

// Struct for a sequence of interfaces__action__Rot_SendGoal_Response.
typedef struct interfaces__action__Rot_SendGoal_Response__Sequence
{
  interfaces__action__Rot_SendGoal_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} interfaces__action__Rot_SendGoal_Response__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.h"

/// Struct defined in action/Rot in the package interfaces.
typedef struct interfaces__action__Rot_GetResult_Request
{
  unique_identifier_msgs__msg__UUID goal_id;
} interfaces__action__Rot_GetResult_Request;

// Struct for a sequence of interfaces__action__Rot_GetResult_Request.
typedef struct interfaces__action__Rot_GetResult_Request__Sequence
{
  interfaces__action__Rot_GetResult_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} interfaces__action__Rot_GetResult_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'result'
// already included above
// #include "interfaces/action/detail/rot__struct.h"

/// Struct defined in action/Rot in the package interfaces.
typedef struct interfaces__action__Rot_GetResult_Response
{
  int8_t status;
  interfaces__action__Rot_Result result;
} interfaces__action__Rot_GetResult_Response;

// Struct for a sequence of interfaces__action__Rot_GetResult_Response.
typedef struct interfaces__action__Rot_GetResult_Response__Sequence
{
  interfaces__action__Rot_GetResult_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} interfaces__action__Rot_GetResult_Response__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.h"
// Member 'feedback'
// already included above
// #include "interfaces/action/detail/rot__struct.h"

/// Struct defined in action/Rot in the package interfaces.
typedef struct interfaces__action__Rot_FeedbackMessage
{
  unique_identifier_msgs__msg__UUID goal_id;
  interfaces__action__Rot_Feedback feedback;
} interfaces__action__Rot_FeedbackMessage;

// Struct for a sequence of interfaces__action__Rot_FeedbackMessage.
typedef struct interfaces__action__Rot_FeedbackMessage__Sequence
{
  interfaces__action__Rot_FeedbackMessage * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} interfaces__action__Rot_FeedbackMessage__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // INTERFACES__ACTION__DETAIL__ROT__STRUCT_H_
