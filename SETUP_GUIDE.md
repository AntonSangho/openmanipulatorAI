# OpenManipulator-X ROS2 Humble 설정 가이드

## 하드웨어 구성

- **보드**: OpenCR R1.0 (USB-to-Dynamixel 브릿지 모드)
- **모터**: Dynamixel XM430-W350 x5 (ID 11~15)
- **연결**: PC ↔ micro USB ↔ OpenCR ↔ Dynamixel 데이지체인
- **전원**: 12V SMPS → OpenCR

## 사전 준비

### 1. OpenCR 펌웨어 업로드 (usb_to_dxl)

OpenCR을 U2D2처럼 동작하는 USB-to-Dynamixel 브릿지로 사용합니다.
`open_manipulator_chain_ROS` 펌웨어는 ROS1 전용이므로 ROS2에서는 사용하지 않습니다.

```bash
arduino-cli compile --fqbn OpenCR:OpenCR:OpenCR -u -p /dev/ttyACM0 \
  ~/.arduino15/packages/OpenCR/hardware/OpenCR/1.5.3/libraries/OpenCR/examples/10.\ Etc/usb_to_dxl/usb_to_dxl.ino
```

> 업로드 실패 시 OpenCR을 부트로더 모드로 진입:
> PUSH SW2를 누른 상태로 Reset 버튼을 눌렀다 놓고, PUSH SW2를 놓은 뒤 업로드

### 2. 필수 패키지 설치

```bash
sudo apt install ros-humble-dynamixel-hardware-interface
sudo apt install ros-humble-moveit-servo
```

### 3. Dynamixel 설정 확인

| 모터 | ID | 모드 | 통신속도 |
|------|-----|------|----------|
| Joint 1~4 | 11~14 | Position Control Mode | 1 Mbps |
| Gripper | 15 | Current based Position Control Mode | 1 Mbps |

## 실행 방법

### 터미널 1: 하드웨어 컨트롤러

```bash
ros2 launch open_manipulator_x_bringup hardware.launch.py port_name:=/dev/ttyACM0
```

정상 실행 시 모터 5개 Ping 성공 및 Torque ON 확인.

### 터미널 2: MoveIt Servo

```bash
ros2 launch open_manipulator_x_moveit_config servo.launch.py
```

### 터미널 3: 키보드 텔레오퍼레이션

```bash
ros2 service call /servo_node/start_servo std_srvs/srv/Trigger && \
ros2 run open_manipulator_x_teleop open_manipulator_x_teleop
```

> MoveIt Servo의 start_servo 서비스를 먼저 수동 호출해야 합니다.
> 텔레옵 노드 내부의 서비스 타임아웃(1초)이 너무 짧아 자동 시작에 실패하기 때문입니다.

### 키보드 조작법

| 키 | 동작 |
|----|------|
| `1` / `q` | Joint1 +/- |
| `2` / `w` | Joint2 +/- |
| `3` / `e` | Joint3 +/- |
| `4` / `r` | Joint4 +/- |
| `o` / `p` | 그리퍼 열기/닫기 |
| `ESC` | 종료 |

## 직접 관절 제어 (topic pub)

MoveIt Servo 없이 직접 trajectory 명령을 보낼 수도 있습니다.

```bash
# 홈 포지션
ros2 topic pub --once /arm_controller/joint_trajectory \
  trajectory_msgs/msg/JointTrajectory \
  "{joint_names: [joint1, joint2, joint3, joint4], \
    points: [{positions: [0.0, 0.0, 0.0, 0.0], time_from_start: {sec: 3, nanosec: 0}}]}"

# Joint1을 1.0 rad으로 이동
ros2 topic pub --once /arm_controller/joint_trajectory \
  trajectory_msgs/msg/JointTrajectory \
  "{joint_names: [joint1, joint2, joint3, joint4], \
    points: [{positions: [1.0, 0.0, 0.0, 0.0], time_from_start: {sec: 2, nanosec: 0}}]}"

# 그리퍼 제어
ros2 action send_goal /gripper_controller/gripper_cmd \
  control_msgs/action/GripperCommand \
  "{command: {position: 0.01, max_effort: 10.0}}"
```

## 간단한 키보드 텔레옵 (MoveIt 불필요)

MoveIt Servo 없이 사용할 수 있는 Python 스크립트:

```bash
python3 ~/projects/open_manipulator/open_manipulator_x_teleop/src/teleop_keyboard.py
```

이 스크립트는 `/arm_controller/joint_trajectory` 토픽에 직접 퍼블리시하므로
터미널 1(hardware.launch.py)만 실행하면 동작합니다.

## 트러블슈팅

| 증상 | 원인 | 해결 |
|------|------|------|
| `COMM_ERROR: no status packet` | 12V 전원 꺼짐 또는 케이블 미연결 | 전원 스위치 확인, 케이블 점검 |
| `Failed to open port /dev/ttyUSB0` | port_name 미지정 | `port_name:=/dev/ttyACM0` 추가 |
| `dynamixel_hardware_interface not found` | 패키지 미설치 | `sudo apt install ros-humble-dynamixel-hardware-interface` |
| `moveit_servo not found` | 패키지 미설치 | `sudo apt install ros-humble-moveit-servo` |
| `FAIL to start moveit_servo` | Servo 서비스 응답 타임아웃 | 텔레옵 실행 전 수동으로 `ros2 service call /servo_node/start_servo std_srvs/srv/Trigger` 실행 |
| OpenCR 펌웨어 업로드 실패 | 부트로더 모드 필요 | PUSH SW2 누른 상태로 Reset → 업로드 |
