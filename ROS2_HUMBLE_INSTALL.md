# ROS2 Humble 설치 가이드 (Ubuntu 22.04)

## 1. 로케일 설정

```bash
sudo apt update && sudo apt install locales
sudo locale-gen en_US en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export LANG=en_US.UTF-8
```

## 2. ROS2 APT 저장소 추가

```bash
sudo apt install software-properties-common
sudo add-apt-repository universe

sudo apt update && sudo apt install curl -y
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg

echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(. /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null
```

## 3. ROS2 Humble 설치

```bash
sudo apt update
sudo apt upgrade -y
sudo apt install ros-humble-desktop -y
```

## 4. 개발 도구 설치

```bash
sudo apt install ros-dev-tools -y
sudo apt install python3-colcon-common-extensions -y
```

## 5. 환경 설정

```bash
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

## 6. 설치 확인

```bash
ros2 --version
ros2 run demo_nodes_cpp talker
# 다른 터미널에서
ros2 run demo_nodes_py listener
```

## 7. colcon 워크스페이스 생성

```bash
mkdir -p ~/colcon_ws/src
cd ~/colcon_ws
colcon build
echo "source ~/colcon_ws/install/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

## 8. OpenManipulator-X 패키지 설치

```bash
cd ~/colcon_ws/src
git clone -b humble https://github.com/ROBOTIS-GIT/open_manipulator.git
cd ~/colcon_ws
rosdep install --from-paths src --ignore-src -r -y
colcon build
source install/setup.bash
```

## 9. 추가 필수 패키지 설치

```bash
sudo apt install ros-humble-dynamixel-hardware-interface
sudo apt install ros-humble-moveit-servo
```

## 10. OpenCR Arduino CLI 설정

> 별도 문서 참고: [ARDUINO_CLI_INSTALL.md](ARDUINO_CLI_INSTALL.md)
