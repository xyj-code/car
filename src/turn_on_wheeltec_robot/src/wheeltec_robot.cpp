#include "wheeltec_robot.h"

#include <algorithm>
#include <chrono>
#include <cstring>
#include <errno.h>
#include <fcntl.h>
#include <memory>
#include <termios.h>
#include <thread>
#include <unistd.h>

sensor_msgs::msg::Imu g_mpu6050;


int main(int argc, char ** argv)
{
  rclcpp::init(argc, argv);
  auto node = std::make_shared<TurnOnRobotNode>();
  node->control();
  node.reset();
  rclcpp::shutdown();
  return 0;
}

TurnOnRobotNode::TurnOnRobotNode()
: Node("wheeltec_robot")
{
  usart_port_name_ = this->declare_parameter<std::string>("usart_port_name", "/dev/ttyUSB0");
  serial_baud_rate_ = this->declare_parameter<int>("serial_baud_rate", 115200);
  odom_frame_id_ = this->declare_parameter<std::string>("odom_frame_id", "odom");
  robot_frame_id_ = this->declare_parameter<std::string>("robot_frame_id", "base_footprint");
  gyro_frame_id_ = this->declare_parameter<std::string>("gyro_frame_id", "gyro_link");
  loop_rate_hz_ = this->declare_parameter<int>("loop_rate_hz", 200);

  base_kp_ = this->declare_parameter<double>("base_kp", 1000.0);
  base_ki_ = this->declare_parameter<double>("base_ki", 100.0);
  base_kd_ = this->declare_parameter<double>("base_kd", 0.0);

  voltage_pub_ = this->create_publisher<std_msgs::msg::Float32>("PowerVoltage", 10);
  odom_pub_ = this->create_publisher<nav_msgs::msg::Odometry>("odom", 50);
  imu_pub_ = this->create_publisher<sensor_msgs::msg::Imu>("imu1", 20);

  cmd_vel_sub_ = this->create_subscription<geometry_msgs::msg::Twist>(
    "cmd_vel",
    100,
    std::bind(&TurnOnRobotNode::cmdVelCallback, this, std::placeholders::_1));

  RCLCPP_INFO(this->get_logger(), "Data ready");

  if (openSerialPort()) {
    RCLCPP_INFO(this->get_logger(), "EPRobot serial port opened");
    sendInitCommand();
    std::this_thread::sleep_for(std::chrono::milliseconds(2200));
  }
}

TurnOnRobotNode::~TurnOnRobotNode()
{
  sendStopCommand();
  closeSerialPort();
  RCLCPP_INFO(this->get_logger(), "Shutting down");
}

void TurnOnRobotNode::control()
{
  last_time_ = this->now();
  last_odom_query_time_ = last_time_;
  last_battery_query_time_ = last_time_;

  rclcpp::Rate rate(static_cast<double>(std::max(loop_rate_hz_, 1)));

  while (rclcpp::ok()) {
    rclcpp::spin_some(shared_from_this());

    now_ = this->now();

    if ((now_ - last_odom_query_time_).seconds() >= 1.0 / 50.0) {
      sendOdomQuery();
      last_odom_query_time_ = now_;
    }

    if ((now_ - last_battery_query_time_).seconds() >= 1.0) {
      sendBatteryQuery();
      last_battery_query_time_ = now_;
    }

    if (getSensorDataNew()) {
      const float dt = static_cast<float>((now_ - last_time_).seconds());
      if (dt > 0.0f) {
        robot_pos_.x += robot_vel_.x * std::cos(robot_pos_.z) * dt;
        robot_pos_.y += robot_vel_.x * std::sin(robot_pos_.z) * dt;
      }
      last_time_ = now_;

      publishOdom();
      publishImu();
      publishVoltage();
    }

    rate.sleep();
  }
}

void TurnOnRobotNode::cmdVelCallback(const geometry_msgs::msg::Twist::SharedPtr msg)
{
  float vx = static_cast<float>(msg->linear.x);
  float vy = static_cast<float>(msg->linear.y);
  float steer = static_cast<float>(msg->angular.z);

  if (vx > 0.0f && vx < 0.1f) {
    vx = 0.1f;
  }
  if (vx < 0.0f && vx > -0.1f) {
    vx = -0.1f;
  }

  RCLCPP_INFO_THROTTLE(
    this->get_logger(),
    *this->get_clock(),
    2000,
    "cmd_vel rx: vx=%.3f vy=%.3f steer=%.3f",
    vx, vy, steer);

  sendMoveCommand(vx, vy, steer);
}

void TurnOnRobotNode::publishImu()
{
  tf2::Quaternion q;
  q.setRPY(0.0, 0.0, static_cast<double>(robot_pos_.z));

  sensor_msgs::msg::Imu imu_msg;
  imu_msg.header.stamp = this->now();
  imu_msg.header.frame_id = gyro_frame_id_;
  imu_msg.orientation = tf2::toMsg(q);
  imu_msg.angular_velocity.z = robot_vel_.z;

  imu_msg.orientation_covariance[0] = 1e6;
  imu_msg.orientation_covariance[4] = 1e6;
  imu_msg.orientation_covariance[8] = 1e-6;
  imu_msg.angular_velocity_covariance[0] = 1e6;
  imu_msg.angular_velocity_covariance[4] = 1e6;
  imu_msg.angular_velocity_covariance[8] = 1e-6;

  imu_pub_->publish(imu_msg);
}

void TurnOnRobotNode::publishOdom()
{
  tf2::Quaternion q;
  q.setRPY(0.0, 0.0, static_cast<double>(robot_pos_.z));

  nav_msgs::msg::Odometry odom_msg;
  odom_msg.header.stamp = this->now();
  odom_msg.header.frame_id = odom_frame_id_;
  odom_msg.child_frame_id = robot_frame_id_;

  odom_msg.pose.pose.position.x = robot_pos_.x;
  odom_msg.pose.pose.position.y = robot_pos_.y;
  odom_msg.pose.pose.orientation = tf2::toMsg(q);

  odom_msg.twist.twist.linear.x = robot_vel_.x;
  odom_msg.twist.twist.linear.y = robot_vel_.y;
  odom_msg.twist.twist.angular.z = robot_vel_.z;

  const bool is_stop =
    std::fabs(robot_vel_.x) < 1e-6 &&
    std::fabs(robot_vel_.y) < 1e-6 &&
    std::fabs(robot_vel_.z) < 1e-6;

  if (is_stop) {
    std::copy(
      ODOM_POSE_COVARIANCE_STOP.begin(),
      ODOM_POSE_COVARIANCE_STOP.end(),
      odom_msg.pose.covariance.begin());
    std::copy(
      ODOM_TWIST_COVARIANCE_STOP.begin(),
      ODOM_TWIST_COVARIANCE_STOP.end(),
      odom_msg.twist.covariance.begin());
  } else {
    std::copy(
      ODOM_POSE_COVARIANCE.begin(),
      ODOM_POSE_COVARIANCE.end(),
      odom_msg.pose.covariance.begin());
    std::copy(
      ODOM_TWIST_COVARIANCE.begin(),
      ODOM_TWIST_COVARIANCE.end(),
      odom_msg.twist.covariance.begin());
  }

  odom_pub_->publish(odom_msg);
}

void TurnOnRobotNode::publishVoltage()
{
  std_msgs::msg::Float32 msg;
  msg.data = power_voltage_;
  voltage_pub_->publish(msg);
}

uint8_t TurnOnRobotNode::crc1Byte(uint8_t data)
{
  uint8_t crc = 0;
  for (int i = 0; i < 8; ++i) {
    if (((crc ^ data) & 0x01U) != 0U) {
      crc ^= 0x18U;
      crc >>= 1U;
      crc |= 0x80U;
    } else {
      crc >>= 1U;
    }
    data >>= 1U;
  }
  return crc;
}

uint8_t TurnOnRobotNode::crcBytes(const uint8_t * data, size_t len)
{
  uint8_t ret = 0;
  for (size_t i = 0; i < len; ++i) {
    ret = crc1Byte(ret ^ data[i]);
  }
  return ret;
}

int16_t TurnOnRobotNode::decodeInt16(uint8_t high, uint8_t low)
{
  return static_cast<int16_t>((static_cast<uint16_t>(high) << 8) | low);
}

void TurnOnRobotNode::encodeInt16(int16_t value, uint8_t & high, uint8_t & low)
{
  high = static_cast<uint8_t>((value >> 8) & 0xFF);
  low = static_cast<uint8_t>(value & 0xFF);
}

void TurnOnRobotNode::sendInitCommand()
{
  std::vector<uint8_t> frame = {0x5A, 0x0C, 0x01, 0x23, 0x03, 0x02, 0x00, 0x00, 0x00, 0x00, 0x00};
  frame.push_back(crcBytes(frame.data(), frame.size()));
  writeSerial(frame.data(), frame.size());
}

void TurnOnRobotNode::sendMoveCommand(float vx, float vy, float steer)
{
  const int16_t vx_mm = static_cast<int16_t>(vx * 1000.0f);
  const int16_t vy_mm = static_cast<int16_t>(vy * 1000.0f);
  const int16_t steer_mrad = static_cast<int16_t>(steer * 1000.0f);
  const int16_t kp = static_cast<int16_t>(base_kp_ * 10.0);
  const int16_t ki = static_cast<int16_t>(base_ki_ * 10.0);
  const int16_t kd = static_cast<int16_t>(base_kd_ * 10.0);

  std::vector<uint8_t> frame = {0x5A, 0x12, 0x01, 0x01, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0};

  encodeInt16(vx_mm, frame[4], frame[5]);
  encodeInt16(vy_mm, frame[6], frame[7]);
  encodeInt16(steer_mrad, frame[8], frame[9]);
  encodeInt16(kp, frame[10], frame[11]);
  encodeInt16(ki, frame[12], frame[13]);
  encodeInt16(kd, frame[14], frame[15]);

  frame.push_back(crcBytes(frame.data(), frame.size()));
  writeSerial(frame.data(), frame.size());
}

void TurnOnRobotNode::sendOdomQuery()
{
  std::vector<uint8_t> frame = {0x5A, 0x07, 0x01, 0x09, 0x01, 0x00};
  frame.push_back(crcBytes(frame.data(), frame.size()));
  writeSerial(frame.data(), frame.size());
}

void TurnOnRobotNode::sendBatteryQuery()
{
  std::vector<uint8_t> frame = {0x5A, 0x06, 0x01, 0x07, 0x00};
  frame.push_back(crcBytes(frame.data(), frame.size()));
  writeSerial(frame.data(), frame.size());
}

bool TurnOnRobotNode::processFrame(const std::vector<uint8_t> & frame)
{
  if (frame.size() < 4) {
    return false;
  }

  switch (frame[3]) {
    case 0x04:
      chassis_.vx_raw = decodeInt16(frame[4], frame[5]);
      chassis_.motor_pwm = decodeInt16(frame[6], frame[7]);
      chassis_.steering_back = decodeInt16(frame[8], frame[9]);
      robot_vel_.x = static_cast<float>(chassis_.vx_raw) / 1000.0f;
      return true;

    case 0x08:
      chassis_.voltage_mv = decodeInt16(frame[4], frame[5]);
      chassis_.current_ma = decodeInt16(frame[6], frame[7]);
      power_voltage_ = static_cast<float>(chassis_.voltage_mv) / 1000.0f;
      return true;

    case 0x0A:
      chassis_.vx_raw = decodeInt16(frame[4], frame[5]);
      chassis_.yaw_deg_x100 = decodeInt16(frame[6], frame[7]);
      chassis_.vyaw_deg_x1000 = decodeInt16(frame[8], frame[9]);

      robot_vel_.x = static_cast<float>(chassis_.vx_raw) / 1000.0f;
      robot_vel_.y = 0.0f;
      robot_pos_.z = -static_cast<float>(chassis_.yaw_deg_x100) / 100.0f * DEG_TO_RAD;
      robot_vel_.z = static_cast<float>(chassis_.vyaw_deg_x1000) / 1000.0f * DEG_TO_RAD;
      return true;

    default:
      return false;
  }
}

bool TurnOnRobotNode::getSensorDataNew()
{
  if (!serial_opened_) {
    return false;
  }

  bool updated = false;
  uint8_t temp[256];

  while (true) {
    const ssize_t n = ::read(serial_fd_, temp, sizeof(temp));
    if (n > 0) {
      rx_buffer_.insert(rx_buffer_.end(), temp, temp + n);
      continue;
    }
    if (n < 0 && errno != EAGAIN && errno != EWOULDBLOCK) {
      RCLCPP_ERROR_THROTTLE(
        this->get_logger(),
        *this->get_clock(),
        2000,
        "Serial read failed: %s",
        std::strerror(errno));
    }
    break;
  }

  while (rx_buffer_.size() >= 2) {
    while (!rx_buffer_.empty() && rx_buffer_.front() != FRAME_HEADER) {
      rx_buffer_.pop_front();
    }

    if (rx_buffer_.size() < 2) {
      break;
    }

    const size_t frame_len = rx_buffer_[1];
    if (frame_len < 6 || frame_len > 64) {
      rx_buffer_.pop_front();
      continue;
    }

    if (rx_buffer_.size() < frame_len) {
      break;
    }

    std::vector<uint8_t> frame(frame_len);
    for (size_t i = 0; i < frame_len; ++i) {
      frame[i] = rx_buffer_.front();
      rx_buffer_.pop_front();
    }

    if (crcBytes(frame.data(), frame.size() - 1) != frame.back()) {
      continue;
    }

    updated = processFrame(frame) || updated;
  }

  return updated;
}

void TurnOnRobotNode::sendStopCommand()
{
  if (!serial_opened_) {
    return;
  }
  sendMoveCommand(0.0f, 0.0f, 0.0f);
}

bool TurnOnRobotNode::openSerialPort()
{
  serial_fd_ = ::open(usart_port_name_.c_str(), O_RDWR | O_NOCTTY | O_SYNC);
  if (serial_fd_ < 0) {
    const int open_errno = errno;
    RCLCPP_ERROR(this->get_logger(), "Failed to open serial port %s: %s",
      usart_port_name_.c_str(), std::strerror(open_errno));
    if (open_errno == EACCES) {
      RCLCPP_ERROR(
        this->get_logger(),
        "Serial permission denied. Run: sudo %s",
        "/home/jetson/yahboom_ws/install/turn_on_wheeltec_robot/share/"
        "turn_on_wheeltec_robot/scripts/wheeltec_udev.sh");
    }
    serial_opened_ = false;
    return false;
  }

  struct termios tty {};
  if (tcgetattr(serial_fd_, &tty) != 0) {
    RCLCPP_ERROR(this->get_logger(), "tcgetattr failed: %s", std::strerror(errno));
    closeSerialPort();
    return false;
  }

  speed_t baud = B115200;
  switch (serial_baud_rate_) {
    case 9600: baud = B9600; break;
    case 19200: baud = B19200; break;
    case 38400: baud = B38400; break;
    case 57600: baud = B57600; break;
    case 115200: baud = B115200; break;
    case 230400: baud = B230400; break;
    default: baud = B115200; break;
  }

  cfsetospeed(&tty, baud);
  cfsetispeed(&tty, baud);

  tty.c_cflag = (tty.c_cflag & ~CSIZE) | CS8;
  tty.c_iflag &= ~IGNBRK;
  tty.c_lflag = 0;
  tty.c_oflag = 0;
  tty.c_cc[VMIN] = 0;
  tty.c_cc[VTIME] = 0;
  tty.c_iflag &= ~(IXON | IXOFF | IXANY);
  tty.c_cflag |= (CLOCAL | CREAD);
  tty.c_cflag &= ~(PARENB | PARODD);
  tty.c_cflag &= ~CSTOPB;
  tty.c_cflag &= ~CRTSCTS;

  if (tcsetattr(serial_fd_, TCSANOW, &tty) != 0) {
    RCLCPP_ERROR(this->get_logger(), "tcsetattr failed: %s", std::strerror(errno));
    closeSerialPort();
    return false;
  }

  tcflush(serial_fd_, TCIOFLUSH);
  serial_opened_ = true;
  return true;
}

void TurnOnRobotNode::closeSerialPort()
{
  if (serial_fd_ >= 0) {
    ::close(serial_fd_);
    serial_fd_ = -1;
  }
  serial_opened_ = false;
}

bool TurnOnRobotNode::writeSerial(const uint8_t * data, size_t len)
{
  if (!serial_opened_) {
    return false;
  }

  size_t total = 0;
  while (total < len) {
    const ssize_t written = ::write(serial_fd_, data + total, len - total);
    if (written < 0) {
      RCLCPP_ERROR_THROTTLE(
        this->get_logger(),
        *this->get_clock(),
        2000,
        "Serial write failed: %s",
        std::strerror(errno));
      return false;
    }
    total += static_cast<size_t>(written);
  }

  return true;
}
