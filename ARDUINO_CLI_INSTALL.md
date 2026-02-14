# Arduino CLI 및 OpenCR 설정 가이드

## 1. Arduino CLI 설치

```bash
curl -fsSL https://raw.githubusercontent.com/arduino/arduino-cli/master/install.sh | sh
sudo mv bin/arduino-cli /usr/local/bin/
```

## 2. OpenCR 보드 매니저 추가

```bash
arduino-cli config init
arduino-cli config add board_manager.additional_urls https://raw.githubusercontent.com/ROBOTIS-GIT/OpenCR/master/arduino/opencr_release/package_opencr_index.json
arduino-cli core update-index
arduino-cli core install OpenCR:OpenCR
```

## 3. USB 권한 설정

```bash
sudo usermod -aG dialout $USER
```

> 권한 적용을 위해 로그아웃 후 다시 로그인 필요

## 4. OpenCR 펌웨어 업로드

### usb_to_dxl (ROS2용 - USB-to-Dynamixel 브릿지)

```bash
arduino-cli compile --fqbn OpenCR:OpenCR:OpenCR -u -p /dev/ttyACM0 \
  ~/.arduino15/packages/OpenCR/hardware/OpenCR/1.5.3/libraries/OpenCR/examples/10.\ Etc/usb_to_dxl/usb_to_dxl.ino
```

### open_manipulator_chain_ROS (ROS1 전용)

```bash
arduino-cli compile --fqbn OpenCR:OpenCR:OpenCR -u -p /dev/ttyACM0 \
  ~/.arduino15/packages/OpenCR/hardware/OpenCR/1.5.3/libraries/OpenManipulator/example/Chain/open_manipulator_chain_ROS/open_manipulator_chain_ROS.ino
```

## 5. 트러블슈팅

### 업로드 실패 (`cmd_read_board_name fail`)

OpenCR을 부트로더 모드로 진입:

1. **PUSH SW2** 버튼을 누른 상태로 유지
2. **Reset** 버튼을 한 번 눌렀다 놓기
3. **PUSH SW2**를 놓기
4. 바로 업로드 명령 실행

### 사용 가능한 OpenCR 예제 목록 확인

```bash
ls ~/.arduino15/packages/OpenCR/hardware/OpenCR/1.5.3/libraries/
```
