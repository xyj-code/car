#ifndef WHEELTEC_ROBOT_H_
#define WHEELTEC_ROBOT_H_

#include <array>
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <deque>
#include <string>
#include <vector>

#include <geometry_msgs/msg/twist.hpp>
#include <nav_msgs/msg/odometry.hpp>
#include <rclcpp/rclcpp.hpp>
#include <sensor_msgs/msg/imu.hpp>
#include <std_msgs/msg/float32.hpp>
#include <tf2/LinearMath/Quaternion.h>
#include <tf2_geometry_msgs/tf2_geometry_msgs.hpp>

constexpr uint8_t FRAME_HEADER = 0x5A;
constexpr float DEG_TO_RAD = 0.017453292519943295f;

extern sensor_msgs::msg::Imu g_mpu6050;

static const std::array<double, 36> ODOM_POSE_COVARIANCE = {
  1e-3, 0, 0, 0, 0, 0,
  0, 1e-3, 0, 0, 0, 0,
  0, 0, 1e6, 0, 0, 0,
  0, 0, 0, 1e6, 0, 0,
  0, 0, 0, 0, 1e6, 0,
  0, 0, 0, 0, 0, 1e3
};

static const std::array<double, 36> ODOM_POSE_COVARIANCE_STOP = {
  1e-9, 0, 0, 0, 0, 0,
  0, 1e-3, 1e-9, 0, 0, 0,
  0, 0, 1e6, 0, 0, 0,
  0, 0, 0, 1e6, 0, 0,
  0, 0, 0, 0, 1e6, 0,
  0, 0, 0, 0, 0, 1e-9
};

static const std::array<double, 36> ODOM_TWIST_COVARIANCE = {
  1e-3, 0, 0, 0, 0, 0,
  0, 1e-3, 0, 0, 0, 0,
  0, 0, 1e6, 0, 0, 0,
  0, 0, 0, 1e6, 0, 0,
  0, 0, 0, 0, 1e6, 0,
  0, 0, 0, 0, 0, 1e3
};

static const std::array<double, 36> ODOM_TWIST_COVARIANCE_STOP = {
  1e-9, 0, 0, 0, 0, 0,
  0, 1e-3, 1e-9, 0, 0, 0,
  0, 0, 1e6, 0, 0, 0,
  0, 0, 0, 1e6, 0, 0,
  0, 0, 0, 0, 1e6, 0,
  0, 0, 0, 0, 0, 1e-9
};

struct VelPosData
{
  float x{0.0f};
  float y{0.0f};
  float z{0.0f};
};

struct ChassisFeedback
{
  int16_t vx_raw{0};
  int16_t motor_pwm{0};
  int16_t steering_back{0};
  int16_t yaw_deg_x100{0};
  int16_t vyaw_deg_x1000{0};
  int16_t voltage_mv{0};
  int16_t current_ma{0};
};

class TurnOnRobotNode : public rclcpp::Node
{
public:
  TurnOnRobotNode();
  ~TurnOnRobotNode() override;

  void control();

private:
  void cmdVelCallback(const geometry_msgs::msg::Twist::SharedPtr msg);
  void publishOdom();
  void publishImu();
  void publishVoltage();

  bool openSerialPort();
  void closeSerialPort();
  bool writeSerial(const uint8_t * data, size_t len);

  uint8_t crc1Byte(uint8_t data);
  uint8_t crcBytes(const uint8_t * data, size_t len);
  static int16_t decodeInt16(uint8_t high, uint8_t low);
  static void encodeInt16(int16_t value, uint8_t & high, uint8_t & low);

  void sendInitCommand();
  void sendMoveCommand(float vx, float vy, float steer);
  void sendOdomQuery();
  void sendBatteryQuery();
  void sendStopCommand();

  bool processFrame(const std::vector<uint8_t> & frame);
  bool getSensorDataNew();

  rclcpp::Subscription<geometry_msgs::msg::Twist>::SharedPtr cmd_vel_sub_;
  rclcpp::Publisher<nav_msgs::msg::Odometry>::SharedPtr odom_pub_;
  rclcpp::Publisher<sensor_msgs::msg::Imu>::SharedPtr imu_pub_;
  rclcpp::Publisher<std_msgs::msg::Float32>::SharedPtr voltage_pub_;

  int serial_fd_{-1};
  bool serial_opened_{false};

  std::string usart_port_name_;
  std::string robot_frame_id_;
  std::string gyro_frame_id_;
  std::string odom_frame_id_;

  int serial_baud_rate_{115200};
  int loop_rate_hz_{200};

  double base_kp_{1000.0};
  double base_ki_{100.0};
  double base_kd_{0.0};

  std::deque<uint8_t> rx_buffer_;
  ChassisFeedback chassis_;
  VelPosData robot_pos_;
  VelPosData robot_vel_;

  rclcpp::Time now_;
  rclcpp::Time last_time_;
  rclcpp::Time last_odom_query_time_;
  rclcpp::Time last_battery_query_time_;

  float power_voltage_{0.0f};
};

#endif
