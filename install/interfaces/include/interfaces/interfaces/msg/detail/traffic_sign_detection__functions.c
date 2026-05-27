// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from interfaces:msg/TrafficSignDetection.idl
// generated code does not contain a copyright notice
#include "interfaces/msg/detail/traffic_sign_detection__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"
// Member `class_name`
// Member `source`
#include "rosidl_runtime_c/string_functions.h"

bool
interfaces__msg__TrafficSignDetection__init(interfaces__msg__TrafficSignDetection * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    interfaces__msg__TrafficSignDetection__fini(msg);
    return false;
  }
  // class_name
  if (!rosidl_runtime_c__String__init(&msg->class_name)) {
    interfaces__msg__TrafficSignDetection__fini(msg);
    return false;
  }
  // legacy_sign_id
  // confidence
  // xmin
  // ymin
  // xmax
  // ymax
  // area_ratio
  // confirmed
  // source
  if (!rosidl_runtime_c__String__init(&msg->source)) {
    interfaces__msg__TrafficSignDetection__fini(msg);
    return false;
  }
  return true;
}

void
interfaces__msg__TrafficSignDetection__fini(interfaces__msg__TrafficSignDetection * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // class_name
  rosidl_runtime_c__String__fini(&msg->class_name);
  // legacy_sign_id
  // confidence
  // xmin
  // ymin
  // xmax
  // ymax
  // area_ratio
  // confirmed
  // source
  rosidl_runtime_c__String__fini(&msg->source);
}

bool
interfaces__msg__TrafficSignDetection__are_equal(const interfaces__msg__TrafficSignDetection * lhs, const interfaces__msg__TrafficSignDetection * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__are_equal(
      &(lhs->header), &(rhs->header)))
  {
    return false;
  }
  // class_name
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->class_name), &(rhs->class_name)))
  {
    return false;
  }
  // legacy_sign_id
  if (lhs->legacy_sign_id != rhs->legacy_sign_id) {
    return false;
  }
  // confidence
  if (lhs->confidence != rhs->confidence) {
    return false;
  }
  // xmin
  if (lhs->xmin != rhs->xmin) {
    return false;
  }
  // ymin
  if (lhs->ymin != rhs->ymin) {
    return false;
  }
  // xmax
  if (lhs->xmax != rhs->xmax) {
    return false;
  }
  // ymax
  if (lhs->ymax != rhs->ymax) {
    return false;
  }
  // area_ratio
  if (lhs->area_ratio != rhs->area_ratio) {
    return false;
  }
  // confirmed
  if (lhs->confirmed != rhs->confirmed) {
    return false;
  }
  // source
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->source), &(rhs->source)))
  {
    return false;
  }
  return true;
}

bool
interfaces__msg__TrafficSignDetection__copy(
  const interfaces__msg__TrafficSignDetection * input,
  interfaces__msg__TrafficSignDetection * output)
{
  if (!input || !output) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__copy(
      &(input->header), &(output->header)))
  {
    return false;
  }
  // class_name
  if (!rosidl_runtime_c__String__copy(
      &(input->class_name), &(output->class_name)))
  {
    return false;
  }
  // legacy_sign_id
  output->legacy_sign_id = input->legacy_sign_id;
  // confidence
  output->confidence = input->confidence;
  // xmin
  output->xmin = input->xmin;
  // ymin
  output->ymin = input->ymin;
  // xmax
  output->xmax = input->xmax;
  // ymax
  output->ymax = input->ymax;
  // area_ratio
  output->area_ratio = input->area_ratio;
  // confirmed
  output->confirmed = input->confirmed;
  // source
  if (!rosidl_runtime_c__String__copy(
      &(input->source), &(output->source)))
  {
    return false;
  }
  return true;
}

interfaces__msg__TrafficSignDetection *
interfaces__msg__TrafficSignDetection__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  interfaces__msg__TrafficSignDetection * msg = (interfaces__msg__TrafficSignDetection *)allocator.allocate(sizeof(interfaces__msg__TrafficSignDetection), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(interfaces__msg__TrafficSignDetection));
  bool success = interfaces__msg__TrafficSignDetection__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
interfaces__msg__TrafficSignDetection__destroy(interfaces__msg__TrafficSignDetection * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    interfaces__msg__TrafficSignDetection__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
interfaces__msg__TrafficSignDetection__Sequence__init(interfaces__msg__TrafficSignDetection__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  interfaces__msg__TrafficSignDetection * data = NULL;

  if (size) {
    data = (interfaces__msg__TrafficSignDetection *)allocator.zero_allocate(size, sizeof(interfaces__msg__TrafficSignDetection), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = interfaces__msg__TrafficSignDetection__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        interfaces__msg__TrafficSignDetection__fini(&data[i - 1]);
      }
      allocator.deallocate(data, allocator.state);
      return false;
    }
  }
  array->data = data;
  array->size = size;
  array->capacity = size;
  return true;
}

void
interfaces__msg__TrafficSignDetection__Sequence__fini(interfaces__msg__TrafficSignDetection__Sequence * array)
{
  if (!array) {
    return;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();

  if (array->data) {
    // ensure that data and capacity values are consistent
    assert(array->capacity > 0);
    // finalize all array elements
    for (size_t i = 0; i < array->capacity; ++i) {
      interfaces__msg__TrafficSignDetection__fini(&array->data[i]);
    }
    allocator.deallocate(array->data, allocator.state);
    array->data = NULL;
    array->size = 0;
    array->capacity = 0;
  } else {
    // ensure that data, size, and capacity values are consistent
    assert(0 == array->size);
    assert(0 == array->capacity);
  }
}

interfaces__msg__TrafficSignDetection__Sequence *
interfaces__msg__TrafficSignDetection__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  interfaces__msg__TrafficSignDetection__Sequence * array = (interfaces__msg__TrafficSignDetection__Sequence *)allocator.allocate(sizeof(interfaces__msg__TrafficSignDetection__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = interfaces__msg__TrafficSignDetection__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
interfaces__msg__TrafficSignDetection__Sequence__destroy(interfaces__msg__TrafficSignDetection__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    interfaces__msg__TrafficSignDetection__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
interfaces__msg__TrafficSignDetection__Sequence__are_equal(const interfaces__msg__TrafficSignDetection__Sequence * lhs, const interfaces__msg__TrafficSignDetection__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!interfaces__msg__TrafficSignDetection__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
interfaces__msg__TrafficSignDetection__Sequence__copy(
  const interfaces__msg__TrafficSignDetection__Sequence * input,
  interfaces__msg__TrafficSignDetection__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(interfaces__msg__TrafficSignDetection);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    interfaces__msg__TrafficSignDetection * data =
      (interfaces__msg__TrafficSignDetection *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!interfaces__msg__TrafficSignDetection__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          interfaces__msg__TrafficSignDetection__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!interfaces__msg__TrafficSignDetection__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
