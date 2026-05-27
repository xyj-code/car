// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from wheeltec_yolo_action:msg/CtrlData.idl
// generated code does not contain a copyright notice
#include "wheeltec_yolo_action/msg/detail/ctrl_data__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


bool
wheeltec_yolo_action__msg__CtrlData__init(wheeltec_yolo_action__msg__CtrlData * msg)
{
  if (!msg) {
    return false;
  }
  // mask_x_left
  // mask_x_right
  // mask_y_top
  // mask_y_bot
  // center_target
  // vel_x
  // vel_y_p
  // vel_y_d
  // vel_z_p
  // vel_z_d
  // en
  return true;
}

void
wheeltec_yolo_action__msg__CtrlData__fini(wheeltec_yolo_action__msg__CtrlData * msg)
{
  if (!msg) {
    return;
  }
  // mask_x_left
  // mask_x_right
  // mask_y_top
  // mask_y_bot
  // center_target
  // vel_x
  // vel_y_p
  // vel_y_d
  // vel_z_p
  // vel_z_d
  // en
}

bool
wheeltec_yolo_action__msg__CtrlData__are_equal(const wheeltec_yolo_action__msg__CtrlData * lhs, const wheeltec_yolo_action__msg__CtrlData * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // mask_x_left
  if (lhs->mask_x_left != rhs->mask_x_left) {
    return false;
  }
  // mask_x_right
  if (lhs->mask_x_right != rhs->mask_x_right) {
    return false;
  }
  // mask_y_top
  if (lhs->mask_y_top != rhs->mask_y_top) {
    return false;
  }
  // mask_y_bot
  if (lhs->mask_y_bot != rhs->mask_y_bot) {
    return false;
  }
  // center_target
  if (lhs->center_target != rhs->center_target) {
    return false;
  }
  // vel_x
  if (lhs->vel_x != rhs->vel_x) {
    return false;
  }
  // vel_y_p
  if (lhs->vel_y_p != rhs->vel_y_p) {
    return false;
  }
  // vel_y_d
  if (lhs->vel_y_d != rhs->vel_y_d) {
    return false;
  }
  // vel_z_p
  if (lhs->vel_z_p != rhs->vel_z_p) {
    return false;
  }
  // vel_z_d
  if (lhs->vel_z_d != rhs->vel_z_d) {
    return false;
  }
  // en
  if (lhs->en != rhs->en) {
    return false;
  }
  return true;
}

bool
wheeltec_yolo_action__msg__CtrlData__copy(
  const wheeltec_yolo_action__msg__CtrlData * input,
  wheeltec_yolo_action__msg__CtrlData * output)
{
  if (!input || !output) {
    return false;
  }
  // mask_x_left
  output->mask_x_left = input->mask_x_left;
  // mask_x_right
  output->mask_x_right = input->mask_x_right;
  // mask_y_top
  output->mask_y_top = input->mask_y_top;
  // mask_y_bot
  output->mask_y_bot = input->mask_y_bot;
  // center_target
  output->center_target = input->center_target;
  // vel_x
  output->vel_x = input->vel_x;
  // vel_y_p
  output->vel_y_p = input->vel_y_p;
  // vel_y_d
  output->vel_y_d = input->vel_y_d;
  // vel_z_p
  output->vel_z_p = input->vel_z_p;
  // vel_z_d
  output->vel_z_d = input->vel_z_d;
  // en
  output->en = input->en;
  return true;
}

wheeltec_yolo_action__msg__CtrlData *
wheeltec_yolo_action__msg__CtrlData__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  wheeltec_yolo_action__msg__CtrlData * msg = (wheeltec_yolo_action__msg__CtrlData *)allocator.allocate(sizeof(wheeltec_yolo_action__msg__CtrlData), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(wheeltec_yolo_action__msg__CtrlData));
  bool success = wheeltec_yolo_action__msg__CtrlData__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
wheeltec_yolo_action__msg__CtrlData__destroy(wheeltec_yolo_action__msg__CtrlData * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    wheeltec_yolo_action__msg__CtrlData__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
wheeltec_yolo_action__msg__CtrlData__Sequence__init(wheeltec_yolo_action__msg__CtrlData__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  wheeltec_yolo_action__msg__CtrlData * data = NULL;

  if (size) {
    data = (wheeltec_yolo_action__msg__CtrlData *)allocator.zero_allocate(size, sizeof(wheeltec_yolo_action__msg__CtrlData), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = wheeltec_yolo_action__msg__CtrlData__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        wheeltec_yolo_action__msg__CtrlData__fini(&data[i - 1]);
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
wheeltec_yolo_action__msg__CtrlData__Sequence__fini(wheeltec_yolo_action__msg__CtrlData__Sequence * array)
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
      wheeltec_yolo_action__msg__CtrlData__fini(&array->data[i]);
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

wheeltec_yolo_action__msg__CtrlData__Sequence *
wheeltec_yolo_action__msg__CtrlData__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  wheeltec_yolo_action__msg__CtrlData__Sequence * array = (wheeltec_yolo_action__msg__CtrlData__Sequence *)allocator.allocate(sizeof(wheeltec_yolo_action__msg__CtrlData__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = wheeltec_yolo_action__msg__CtrlData__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
wheeltec_yolo_action__msg__CtrlData__Sequence__destroy(wheeltec_yolo_action__msg__CtrlData__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    wheeltec_yolo_action__msg__CtrlData__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
wheeltec_yolo_action__msg__CtrlData__Sequence__are_equal(const wheeltec_yolo_action__msg__CtrlData__Sequence * lhs, const wheeltec_yolo_action__msg__CtrlData__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!wheeltec_yolo_action__msg__CtrlData__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
wheeltec_yolo_action__msg__CtrlData__Sequence__copy(
  const wheeltec_yolo_action__msg__CtrlData__Sequence * input,
  wheeltec_yolo_action__msg__CtrlData__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(wheeltec_yolo_action__msg__CtrlData);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    wheeltec_yolo_action__msg__CtrlData * data =
      (wheeltec_yolo_action__msg__CtrlData *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!wheeltec_yolo_action__msg__CtrlData__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          wheeltec_yolo_action__msg__CtrlData__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!wheeltec_yolo_action__msg__CtrlData__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
