# generated from rosidl_generator_py/resource/_idl.py.em
# with input from interfaces:msg/TrafficSignDetection.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_TrafficSignDetection(type):
    """Metaclass of message 'TrafficSignDetection'."""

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
            module = import_type_support('interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'interfaces.msg.TrafficSignDetection')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__traffic_sign_detection
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__traffic_sign_detection
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__traffic_sign_detection
            cls._TYPE_SUPPORT = module.type_support_msg__msg__traffic_sign_detection
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__traffic_sign_detection

            from std_msgs.msg import Header
            if Header.__class__._TYPE_SUPPORT is None:
                Header.__class__.__import_type_support__()

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class TrafficSignDetection(metaclass=Metaclass_TrafficSignDetection):
    """Message class 'TrafficSignDetection'."""

    __slots__ = [
        '_header',
        '_class_name',
        '_legacy_sign_id',
        '_confidence',
        '_xmin',
        '_ymin',
        '_xmax',
        '_ymax',
        '_area_ratio',
        '_confirmed',
        '_source',
    ]

    _fields_and_field_types = {
        'header': 'std_msgs/Header',
        'class_name': 'string',
        'legacy_sign_id': 'int32',
        'confidence': 'float',
        'xmin': 'int32',
        'ymin': 'int32',
        'xmax': 'int32',
        'ymax': 'int32',
        'area_ratio': 'float',
        'confirmed': 'boolean',
        'source': 'string',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['std_msgs', 'msg'], 'Header'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        from std_msgs.msg import Header
        self.header = kwargs.get('header', Header())
        self.class_name = kwargs.get('class_name', str())
        self.legacy_sign_id = kwargs.get('legacy_sign_id', int())
        self.confidence = kwargs.get('confidence', float())
        self.xmin = kwargs.get('xmin', int())
        self.ymin = kwargs.get('ymin', int())
        self.xmax = kwargs.get('xmax', int())
        self.ymax = kwargs.get('ymax', int())
        self.area_ratio = kwargs.get('area_ratio', float())
        self.confirmed = kwargs.get('confirmed', bool())
        self.source = kwargs.get('source', str())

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
        if self.header != other.header:
            return False
        if self.class_name != other.class_name:
            return False
        if self.legacy_sign_id != other.legacy_sign_id:
            return False
        if self.confidence != other.confidence:
            return False
        if self.xmin != other.xmin:
            return False
        if self.ymin != other.ymin:
            return False
        if self.xmax != other.xmax:
            return False
        if self.ymax != other.ymax:
            return False
        if self.area_ratio != other.area_ratio:
            return False
        if self.confirmed != other.confirmed:
            return False
        if self.source != other.source:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def header(self):
        """Message field 'header'."""
        return self._header

    @header.setter
    def header(self, value):
        if __debug__:
            from std_msgs.msg import Header
            assert \
                isinstance(value, Header), \
                "The 'header' field must be a sub message of type 'Header'"
        self._header = value

    @builtins.property
    def class_name(self):
        """Message field 'class_name'."""
        return self._class_name

    @class_name.setter
    def class_name(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'class_name' field must be of type 'str'"
        self._class_name = value

    @builtins.property
    def legacy_sign_id(self):
        """Message field 'legacy_sign_id'."""
        return self._legacy_sign_id

    @legacy_sign_id.setter
    def legacy_sign_id(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'legacy_sign_id' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'legacy_sign_id' field must be an integer in [-2147483648, 2147483647]"
        self._legacy_sign_id = value

    @builtins.property
    def confidence(self):
        """Message field 'confidence'."""
        return self._confidence

    @confidence.setter
    def confidence(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'confidence' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'confidence' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._confidence = value

    @builtins.property
    def xmin(self):
        """Message field 'xmin'."""
        return self._xmin

    @xmin.setter
    def xmin(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'xmin' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'xmin' field must be an integer in [-2147483648, 2147483647]"
        self._xmin = value

    @builtins.property
    def ymin(self):
        """Message field 'ymin'."""
        return self._ymin

    @ymin.setter
    def ymin(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'ymin' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'ymin' field must be an integer in [-2147483648, 2147483647]"
        self._ymin = value

    @builtins.property
    def xmax(self):
        """Message field 'xmax'."""
        return self._xmax

    @xmax.setter
    def xmax(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'xmax' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'xmax' field must be an integer in [-2147483648, 2147483647]"
        self._xmax = value

    @builtins.property
    def ymax(self):
        """Message field 'ymax'."""
        return self._ymax

    @ymax.setter
    def ymax(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'ymax' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'ymax' field must be an integer in [-2147483648, 2147483647]"
        self._ymax = value

    @builtins.property
    def area_ratio(self):
        """Message field 'area_ratio'."""
        return self._area_ratio

    @area_ratio.setter
    def area_ratio(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'area_ratio' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'area_ratio' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._area_ratio = value

    @builtins.property
    def confirmed(self):
        """Message field 'confirmed'."""
        return self._confirmed

    @confirmed.setter
    def confirmed(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'confirmed' field must be of type 'bool'"
        self._confirmed = value

    @builtins.property
    def source(self):
        """Message field 'source'."""
        return self._source

    @source.setter
    def source(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'source' field must be of type 'str'"
        self._source = value
