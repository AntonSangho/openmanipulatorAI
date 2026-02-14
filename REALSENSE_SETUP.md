# Intel RealSense D435i 설치 가이드

## 하드웨어

- **카메라**: Intel RealSense D435i (스테레오 비전 + IMU)
- **연결**: USB 3.0 (USB 2.0에서도 동작하나 해상도/FPS 제한)

## 1. RealSense SDK 2.0 (librealsense2) 설치

ROS2 Humble APT 저장소에서 설치합니다.

```bash
sudo apt update
sudo apt install ros-humble-librealsense2*
```

## 2. RealSense ROS2 Wrapper 설치

```bash
sudo apt install ros-humble-realsense2-*
```

## 3. 커널 패치 (librealsense2-dkms) 설치

커널 6.x에서 UVC 드라이버 호환성 문제로 프레임 타임아웃(`Frames didn't arrived within 5 seconds`)이 발생할 수 있습니다.
Intel 공식 저장소에서 DKMS 커널 패치를 설치하면 해결됩니다.

```bash
# Intel 공식 저장소 추가
sudo mkdir -p /etc/apt/keyrings
curl -sSf https://librealsense.intel.com/Debian/librealsense.pgp | sudo tee /etc/apt/keyrings/librealsense.pgp > /dev/null
echo "deb [signed-by=/etc/apt/keyrings/librealsense.pgp] https://librealsense.intel.com/Debian/apt-repo `lsb_release -cs` main" | sudo tee /etc/apt/sources.list.d/librealsense.list

# 업데이트 후 DKMS 설치
sudo apt update
sudo apt install librealsense2-dkms
```

> 설치 후 카메라를 USB에서 뺐다가 다시 꽂으세요.

## 4. 설치 확인

```bash
# 설치된 패키지 확인
dpkg -l | grep realsense

# ROS2 패키지 확인
ros2 pkg list | grep realsense
```

## 5. 카메라 노드 실행

### 기본 실행

```bash
ros2 launch realsense2_camera rs_launch.py
```

### 주요 파라미터

```bash
# Depth + Color + IMU 활성화
ros2 launch realsense2_camera rs_launch.py \
  enable_depth:=true \
  enable_color:=true \
  enable_gyro:=true \
  enable_accel:=true

# Pointcloud 활성화
ros2 launch realsense2_camera rs_launch.py \
  pointcloud.enable:=true

# 해상도 및 FPS 설정
ros2 launch realsense2_camera rs_launch.py \
  depth_module.depth_profile:=640x480x30 \
  rgb_camera.color_profile:=640x480x30
```

## 6. 토픽 확인

```bash
# 카메라 관련 토픽 목록
ros2 topic list | grep camera
```

### 주요 토픽

| 토픽 | 설명 |
|------|------|
| `/camera/camera/color/image_raw` | RGB 이미지 |
| `/camera/camera/depth/image_rect_raw` | 깊이 이미지 |
| `/camera/camera/color/camera_info` | RGB 카메라 내부 파라미터 |
| `/camera/camera/depth/camera_info` | 깊이 카메라 내부 파라미터 |
| `/camera/camera/imu` | IMU 데이터 (가속도 + 자이로) |
| `/camera/camera/depth/color/points` | 컬러 포인트클라우드 (활성화 시) |

## 7. 이미지 확인 (RViz2)

```bash
# 터미널 1: 카메라 노드
ros2 launch realsense2_camera rs_launch.py

# 터미널 2: RViz2
rviz2
```

RViz2에서:
1. **Add** → **By topic** → `/camera/camera/color/image_raw` → **Image** 선택
2. **Add** → **By topic** → `/camera/camera/depth/image_rect_raw` → **Image** 선택

## 8. rqt_image_view로 간단히 확인

```bash
ros2 run rqt_image_view rqt_image_view
```

드롭다운에서 `/camera/camera/color/image_raw` 선택.

## 트러블슈팅

| 증상 | 원인 | 해결 |
|------|------|------|
| `No RealSense devices were found` | USB 미연결 또는 권한 없음 | USB 3.0 포트에 다시 연결, `sudo dmesg \| tail`로 인식 확인 |
| `failed to open usb interface` | udev 규칙 미설정 | 아래 udev 규칙 설정 참고 |
| 깊이 이미지가 검게 나옴 | USB 2.0 연결 | USB 3.0 포트 사용 |
| `Frames didn't arrived within 5 seconds` | 커널 UVC 드라이버 호환성 문제 | Step 3의 `librealsense2-dkms` 설치 |
| FPS가 낮음 | USB 대역폭 부족 | 해상도 낮추기 또는 USB 3.0 포트 변경 |

### udev 규칙 설정 (권한 문제 시)

```bash
# librealsense2 패키지 설치 시 자동 설정되지만, 문제가 있을 경우 수동 설정
sudo cp /opt/ros/humble/lib/udev/rules.d/99-realsense-libusb.rules /etc/udev/rules.d/
sudo udevadm control --reload-rules && sudo udevadm trigger
```

> USB 연결을 뺐다가 다시 꽂으면 적용됩니다.
