# OpenManipulator-X AI Project

로봇 매니퓰레이터와 3D 카메라를 활용한 AI 기반 로봇 제어 프로젝트

## 개발 환경

| 구성 요소 | 세부 사항 |
|-----------|----------|
| **OS** | Ubuntu 22.04 LTS |
| **ROS** | ROS2 Humble Hawksbill |
| **로봇** | OpenManipulator-X (Dynamixel XM430-W350 x5) |
| **제어 보드** | OpenCR 1.0 (USB-to-Dynamixel 브릿지 모드) |
| **펌웨어 도구** | Arduino CLI |
| **3D 카메라** | Intel RealSense D435i |

## 시스템 구성도

```
Intel RealSense D435i
        │ (USB 3.0)
        ▼
   ┌─────────┐     micro USB     ┌─────────┐     Daisy Chain
   │   PC    │ ◄───────────────► │ OpenCR  │ ◄──────────────► Dynamixel x5
   │ Ubuntu  │                   │  1.0    │                  (ID 11~15)
   │ ROS2    │                   │         │
   └─────────┘                   └─────────┘
                                  12V SMPS ▲
```

## 설치 가이드

설치는 아래 순서대로 진행합니다.

1. **[ROS2 Humble 설치](ROS2_HUMBLE_INSTALL.md)** - Ubuntu 22.04에 ROS2 및 OpenManipulator-X 패키지 설치
2. **[Arduino CLI 및 OpenCR 설정](ARDUINO_CLI_INSTALL.md)** - Arduino CLI 설치, OpenCR 보드 매니저 등록, 펌웨어 업로드
3. **[하드웨어 설정 및 실행](SETUP_GUIDE.md)** - Dynamixel 설정 확인, 하드웨어 브링업, 텔레오퍼레이션
4. **[RealSense D435i 설정](REALSENSE_SETUP.md)** - Intel RealSense SDK 및 ROS2 Wrapper 설치, 카메라 노드 실행

## 주요 하드웨어

### OpenManipulator-X

ROBOTIS의 오픈소스 4DOF + 그리퍼 로봇 매니퓰레이터

- 관절 모터: Dynamixel XM430-W350 x4 (Joint 1~4, ID 11~14)
- 그리퍼 모터: Dynamixel XM430-W350 x1 (ID 15)
- 제어 모드: Position Control / Current-based Position Control (그리퍼)
- 통신 속도: 1 Mbps

### OpenCR 1.0

ROBOTIS의 오픈소스 임베디드 컨트롤러

- ROS2 환경에서는 `usb_to_dxl` 펌웨어를 업로드하여 USB-to-Dynamixel 브릿지로 사용
- Arduino CLI를 통해 펌웨어 컴파일 및 업로드

### Intel RealSense D435i

스테레오 비전 기반 3D 깊이 카메라

- 깊이 해상도: 최대 1280x720
- RGB 해상도: 최대 1920x1080
- IMU 내장 (가속도계 + 자이로스코프)
- USB 3.0 연결

## 프로젝트 구조

```
openmanipulatorAI/
├── README.md                  # 프로젝트 개요 (현재 파일)
├── ROS2_HUMBLE_INSTALL.md     # ROS2 설치 가이드
├── ARDUINO_CLI_INSTALL.md     # Arduino CLI / OpenCR 설정
├── SETUP_GUIDE.md             # 하드웨어 설정 및 실행 가이드
├── REALSENSE_SETUP.md         # RealSense D435i 설치 가이드
└── teleop_keyboard.py         # 키보드 텔레오퍼레이션 스크립트
```
