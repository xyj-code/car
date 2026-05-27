# generated from ament/cmake/core/templates/nameConfig.cmake.in

# prevent multiple inclusion
if(_velpub_CONFIG_INCLUDED)
  # ensure to keep the found flag the same
  if(NOT DEFINED velpub_FOUND)
    # explicitly set it to FALSE, otherwise CMake will set it to TRUE
    set(velpub_FOUND FALSE)
  elseif(NOT velpub_FOUND)
    # use separate condition to avoid uninitialized variable warning
    set(velpub_FOUND FALSE)
  endif()
  return()
endif()
set(_velpub_CONFIG_INCLUDED TRUE)

# output package information
if(NOT velpub_FIND_QUIETLY)
  message(STATUS "Found velpub: 0.1.0 (${velpub_DIR})")
endif()

# warn when using a deprecated package
if(NOT "" STREQUAL "")
  set(_msg "Package 'velpub' is deprecated")
  # append custom deprecation text if available
  if(NOT "" STREQUAL "TRUE")
    set(_msg "${_msg} ()")
  endif()
  # optionally quiet the deprecation message
  if(NOT ${velpub_DEPRECATED_QUIET})
    message(DEPRECATION "${_msg}")
  endif()
endif()

# flag package as ament-based to distinguish it after being find_package()-ed
set(velpub_FOUND_AMENT_PACKAGE TRUE)

# include all config extra files
set(_extras "")
foreach(_extra ${_extras})
  include("${velpub_DIR}/${_extra}")
endforeach()
