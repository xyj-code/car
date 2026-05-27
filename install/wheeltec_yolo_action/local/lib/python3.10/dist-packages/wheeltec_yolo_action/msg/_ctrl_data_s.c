// generated from rosidl_generator_py/resource/_idl_support.c.em
// with input from wheeltec_yolo_action:msg/CtrlData.idl
// generated code does not contain a copyright notice
#define NPY_NO_DEPRECATED_API NPY_1_7_API_VERSION
#include <Python.h>
#include <stdbool.h>
#ifndef _WIN32
# pragma GCC diagnostic push
# pragma GCC diagnostic ignored "-Wunused-function"
#endif
#include "numpy/ndarrayobject.h"
#ifndef _WIN32
# pragma GCC diagnostic pop
#endif
#include "rosidl_runtime_c/visibility_control.h"
#include "wheeltec_yolo_action/msg/detail/ctrl_data__struct.h"
#include "wheeltec_yolo_action/msg/detail/ctrl_data__functions.h"


ROSIDL_GENERATOR_C_EXPORT
bool wheeltec_yolo_action__msg__ctrl_data__convert_from_py(PyObject * _pymsg, void * _ros_message)
{
  // check that the passed message is of the expected Python class
  {
    char full_classname_dest[45];
    {
      char * class_name = NULL;
      char * module_name = NULL;
      {
        PyObject * class_attr = PyObject_GetAttrString(_pymsg, "__class__");
        if (class_attr) {
          PyObject * name_attr = PyObject_GetAttrString(class_attr, "__name__");
          if (name_attr) {
            class_name = (char *)PyUnicode_1BYTE_DATA(name_attr);
            Py_DECREF(name_attr);
          }
          PyObject * module_attr = PyObject_GetAttrString(class_attr, "__module__");
          if (module_attr) {
            module_name = (char *)PyUnicode_1BYTE_DATA(module_attr);
            Py_DECREF(module_attr);
          }
          Py_DECREF(class_attr);
        }
      }
      if (!class_name || !module_name) {
        return false;
      }
      snprintf(full_classname_dest, sizeof(full_classname_dest), "%s.%s", module_name, class_name);
    }
    assert(strncmp("wheeltec_yolo_action.msg._ctrl_data.CtrlData", full_classname_dest, 44) == 0);
  }
  wheeltec_yolo_action__msg__CtrlData * ros_message = _ros_message;
  {  // mask_x_left
    PyObject * field = PyObject_GetAttrString(_pymsg, "mask_x_left");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->mask_x_left = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // mask_x_right
    PyObject * field = PyObject_GetAttrString(_pymsg, "mask_x_right");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->mask_x_right = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // mask_y_top
    PyObject * field = PyObject_GetAttrString(_pymsg, "mask_y_top");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->mask_y_top = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // mask_y_bot
    PyObject * field = PyObject_GetAttrString(_pymsg, "mask_y_bot");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->mask_y_bot = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // center_target
    PyObject * field = PyObject_GetAttrString(_pymsg, "center_target");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->center_target = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // vel_x
    PyObject * field = PyObject_GetAttrString(_pymsg, "vel_x");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->vel_x = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // vel_y_p
    PyObject * field = PyObject_GetAttrString(_pymsg, "vel_y_p");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->vel_y_p = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // vel_y_d
    PyObject * field = PyObject_GetAttrString(_pymsg, "vel_y_d");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->vel_y_d = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // vel_z_p
    PyObject * field = PyObject_GetAttrString(_pymsg, "vel_z_p");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->vel_z_p = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // vel_z_d
    PyObject * field = PyObject_GetAttrString(_pymsg, "vel_z_d");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->vel_z_d = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // en
    PyObject * field = PyObject_GetAttrString(_pymsg, "en");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->en = (int8_t)PyLong_AsLong(field);
    Py_DECREF(field);
  }

  return true;
}

ROSIDL_GENERATOR_C_EXPORT
PyObject * wheeltec_yolo_action__msg__ctrl_data__convert_to_py(void * raw_ros_message)
{
  /* NOTE(esteve): Call constructor of CtrlData */
  PyObject * _pymessage = NULL;
  {
    PyObject * pymessage_module = PyImport_ImportModule("wheeltec_yolo_action.msg._ctrl_data");
    assert(pymessage_module);
    PyObject * pymessage_class = PyObject_GetAttrString(pymessage_module, "CtrlData");
    assert(pymessage_class);
    Py_DECREF(pymessage_module);
    _pymessage = PyObject_CallObject(pymessage_class, NULL);
    Py_DECREF(pymessage_class);
    if (!_pymessage) {
      return NULL;
    }
  }
  wheeltec_yolo_action__msg__CtrlData * ros_message = (wheeltec_yolo_action__msg__CtrlData *)raw_ros_message;
  {  // mask_x_left
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->mask_x_left);
    {
      int rc = PyObject_SetAttrString(_pymessage, "mask_x_left", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // mask_x_right
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->mask_x_right);
    {
      int rc = PyObject_SetAttrString(_pymessage, "mask_x_right", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // mask_y_top
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->mask_y_top);
    {
      int rc = PyObject_SetAttrString(_pymessage, "mask_y_top", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // mask_y_bot
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->mask_y_bot);
    {
      int rc = PyObject_SetAttrString(_pymessage, "mask_y_bot", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // center_target
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->center_target);
    {
      int rc = PyObject_SetAttrString(_pymessage, "center_target", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // vel_x
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->vel_x);
    {
      int rc = PyObject_SetAttrString(_pymessage, "vel_x", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // vel_y_p
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->vel_y_p);
    {
      int rc = PyObject_SetAttrString(_pymessage, "vel_y_p", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // vel_y_d
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->vel_y_d);
    {
      int rc = PyObject_SetAttrString(_pymessage, "vel_y_d", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // vel_z_p
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->vel_z_p);
    {
      int rc = PyObject_SetAttrString(_pymessage, "vel_z_p", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // vel_z_d
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->vel_z_d);
    {
      int rc = PyObject_SetAttrString(_pymessage, "vel_z_d", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // en
    PyObject * field = NULL;
    field = PyLong_FromLong(ros_message->en);
    {
      int rc = PyObject_SetAttrString(_pymessage, "en", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }

  // ownership of _pymessage is transferred to the caller
  return _pymessage;
}
