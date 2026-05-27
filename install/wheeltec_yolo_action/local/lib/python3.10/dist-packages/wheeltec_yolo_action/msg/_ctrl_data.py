# generated from rosidl_generator_py/resource/_idl.py.em
# with input from wheeltec_yolo_action:msg/CtrlData.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_CtrlData(type):
    """Metaclass of message 'CtrlData'."""

    _CREATE_ROS_MESSAGE = None
    _CONVERT_FROM_PY = None
    _CONVERT_TO_PY = None
    _DESTROY_ROS_MESSAGE = None
    _TYPE_SUPPORT = None

    __constants = {
    }

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('wheeltec_yolo_action')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'wheeltec_yolo_action.msg.CtrlData')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__ctrl_data
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__ctrl_data
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__ctrl_data
            cls._TYPE_SUPPORT = module.type_support_msg__msg__ctrl_data
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__ctrl_data

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class CtrlData(metaclass=Metaclass_CtrlData):
    """Message class 'CtrlData'."""

    __slots__ = [
        '_mask_x_left',
        '_mask_x_right',
        '_mask_y_top',
        '_mask_y_bot',
        '_center_target',
        '_vel_x',
        '_vel_y_p',
        '_vel_y_d',
        '_vel_z_p',
        '_vel_z_d',
        '_en',
    ]

    _fields_and_field_types = {
        'mask_x_left': 'float',
        'mask_x_right': 'float',
        'mask_y_top': 'float',
        'mask_y_bot': 'float',
        'center_target': 'float',
        'vel_x': 'float',
        'vel_y_p': 'float',
        'vel_y_d': 'float',
        'vel_z_p': 'float',
        'vel_z_d': 'float',
        'en': 'int8',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('int8'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.mask_x_left = kwargs.get('mask_x_left', float())
        self.mask_x_right = kwargs.get('mask_x_right', float())
        self.mask_y_top = kwargs.get('mask_y_top', float())
        self.mask_y_bot = kwargs.get('mask_y_bot', float())
        self.center_target = kwargs.get('center_target', float())
        self.vel_x = kwargs.get('vel_x', float())
        self.vel_y_p = kwargs.get('vel_y_p', float())
        self.vel_y_d = kwargs.get('vel_y_d', float())
        self.vel_z_p = kwargs.get('vel_z_p', float())
        self.vel_z_d = kwargs.get('vel_z_d', float())
        self.en = kwargs.get('en', int())

    def __repr__(self):
        typename = self.__class__.__module__.split('.')
        typename.pop()
        typename.append(self.__class__.__name__)
        args = []
        for s, t in zip(self.__slots__, self.SLOT_TYPES):
            field = getattr(self, s)
            fieldstr = repr(field)
            # We use Python array type for fields that can be directly stored
            # in them, and "normal" sequences for everything else.  If it is
            # a type that we store in an array, strip off the 'array' portion.
            if (
                isinstance(t, rosidl_parser.definition.AbstractSequence) and
                isinstance(t.value_type, rosidl_parser.definition.BasicType) and
                t.value_type.typename in ['float', 'double', 'int8', 'uint8', 'int16', 'uint16', 'int32', 'uint32', 'int64', 'uint64']
            ):
                if len(field) == 0:
                    fieldstr = '[]'
                else:
                    assert fieldstr.startswith('array(')
                    prefix = "array('X', "
                    suffix = ')'
                    fieldstr = fieldstr[len(prefix):-len(suffix)]
            args.append(s[1:] + '=' + fieldstr)
        return '%s(%s)' % ('.'.join(typename), ', '.join(args))

    def __eq__(self, other):
        if not isinstance(other, self.__class__):
            return False
        if self.mask_x_left != other.mask_x_left:
            return False
        if self.mask_x_right != other.mask_x_right:
            return False
        if self.mask_y_top != other.mask_y_top:
            return False
        if self.mask_y_bot != other.mask_y_bot:
            return False
        if self.center_target != other.center_target:
            return False
        if self.vel_x != other.vel_x:
            return False
        if self.vel_y_p != other.vel_y_p:
            return False
        if self.vel_y_d != other.vel_y_d:
            return False
        if self.vel_z_p != other.vel_z_p:
            return False
        if self.vel_z_d != other.vel_z_d:
            return False
        if self.en != other.en:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def mask_x_left(self):
        """Message field 'mask_x_left'."""
        return self._mask_x_left

    @mask_x_left.setter
    def mask_x_left(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'mask_x_left' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'mask_x_left' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._mask_x_left = value

    @builtins.property
    def mask_x_right(self):
        """Message field 'mask_x_right'."""
        return self._mask_x_right

    @mask_x_right.setter
    def mask_x_right(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'mask_x_right' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'mask_x_right' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._mask_x_right = value

    @builtins.property
    def mask_y_top(self):
        """Message field 'mask_y_top'."""
        return self._mask_y_top

    @mask_y_top.setter
    def mask_y_top(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'mask_y_top' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'mask_y_top' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._mask_y_top = value

    @builtins.property
    def mask_y_bot(self):
        """Message field 'mask_y_bot'."""
        return self._mask_y_bot

    @mask_y_bot.setter
    def mask_y_bot(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'mask_y_bot' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'mask_y_bot' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._mask_y_bot = value

    @builtins.property
    def center_target(self):
        """Message field 'center_target'."""
        return self._center_target

    @center_target.setter
    def center_target(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'center_target' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'center_target' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._center_target = value

    @builtins.property
    def vel_x(self):
        """Message field 'vel_x'."""
        return self._vel_x

    @vel_x.setter
    def vel_x(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'vel_x' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'vel_x' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._vel_x = value

    @builtins.property
    def vel_y_p(self):
        """Message field 'vel_y_p'."""
        return self._vel_y_p

    @vel_y_p.setter
    def vel_y_p(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'vel_y_p' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'vel_y_p' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._vel_y_p = value

    @builtins.property
    def vel_y_d(self):
        """Message field 'vel_y_d'."""
        return self._vel_y_d

    @vel_y_d.setter
    def vel_y_d(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'vel_y_d' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'vel_y_d' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._vel_y_d = value

    @builtins.property
    def vel_z_p(self):
        """Message field 'vel_z_p'."""
        return self._vel_z_p

    @vel_z_p.setter
    def vel_z_p(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'vel_z_p' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'vel_z_p' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._vel_z_p = value

    @builtins.property
    def vel_z_d(self):
        """Message field 'vel_z_d'."""
        return self._vel_z_d

    @vel_z_d.setter
    def vel_z_d(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'vel_z_d' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'vel_z_d' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._vel_z_d = value

    @builtins.property
    def en(self):
        """Message field 'en'."""
        return self._en

    @en.setter
    def en(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'en' field must be of type 'int'"
            assert value >= -128 and value < 128, \
                "The 'en' field must be an integer in [-128, 127]"
        self._en = value
