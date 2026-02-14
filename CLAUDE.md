# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

OpenManipulator-X + Intel RealSense D435i 기반 AI 로봇 제어 프로젝트. 문서와 커스텀 스크립트로 구성되며, 로봇 제어 핵심 로직은 외부 ROS2 패키지에 의존합니다.

## Environment

- **OS**: Ubuntu 22.04 LTS
- **ROS2**: Humble Hawksbill
- **Python**: 3.x (ROS2 기본)
- **언어**: 문서 및 코드 주석은 한국어

## Architecture

```
PC (ROS2 Humble)
├── RealSense D435i ←── USB 3.0 ──→ /camera/camera/* 토픽
└── OpenCR 1.0 ←── micro USB ──→ Dynamixel x5 (ID 11~15)
```

- **로봇 제어**: `open_manipulator_x_bringup` → `hardware.launch.py` (포트: `/dev/ttyACM0`)
- **카메라**: `realsense2_camera` → `rs_launch.py`
- **텔레옵**: `teleop_keyboard.py` — `/arm_controller/joint_trajectory` 퍼블리시, `/gripper_controller/gripper_cmd` 액션

## Key Commands

```bash
# 로봇 하드웨어 브링업
ros2 launch open_manipulator_x_bringup hardware.launch.py port_name:=/dev/ttyACM0

# MoveIt Servo (선택)
ros2 launch open_manipulator_x_moveit_config servo.launch.py

# 카메라 노드
ros2 launch realsense2_camera rs_launch.py

# 키보드 텔레옵 (hardware.launch.py만 필요)
python3 teleop_keyboard.py

# colcon 빌드 (워크스페이스: ~/colcon_ws)
cd ~/colcon_ws && colcon build && source install/setup.bash
```

## ROS2 Topic Reference

| 토픽 | 용도 |
|------|------|
| `/arm_controller/joint_trajectory` | 관절 명령 (JointTrajectory) |
| `/gripper_controller/gripper_cmd` | 그리퍼 액션 (GripperCommand) |
| `/joint_states` | 현재 관절 상태 |
| `/camera/camera/color/image_raw` | RGB 이미지 |
| `/camera/camera/depth/image_rect_raw` | 깊이 이미지 |

## Dependencies (외부 패키지)

- `ros-humble-dynamixel-hardware-interface`
- `ros-humble-moveit-servo`
- `ros-humble-librealsense2*`, `ros-humble-realsense2-*`
- `librealsense2-dkms` (Intel 공식 저장소, 커널 6.x 호환용)
- OpenManipulator-X 소스: `~/colcon_ws/src/open_manipulator` (humble 브랜치)

## Known Issues

- RealSense가 USB 2.1로 인식될 경우 640x480x15로 제한됨 (USB 3.0 케이블 필요)
- 커널 6.x에서 `librealsense2-dkms` 미설치 시 프레임 타임아웃 발생
- MoveIt Servo `start_servo` 서비스는 텔레옵 전에 수동 호출 필요 (자동 시작 타임아웃 1초로 실패)
