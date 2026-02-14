#!/usr/bin/env python3
import sys
import termios
import tty
import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from builtin_interfaces.msg import Duration
from sensor_msgs.msg import JointState

STEP = 0.05
GRIPPER_STEP = 0.002

INSTRUCTIONS = """
---------------------------
OpenManipulator-X 키보드 텔레옵
---------------------------
  1/q : Joint1 +/-
  2/w : Joint2 +/-
  3/e : Joint3 +/-
  4/r : Joint4 +/-
  o/p : 그리퍼 열기/닫기
  h   : 홈 포지션
  ESC : 종료
---------------------------
"""

class TeleopKeyboard(Node):
    def __init__(self):
        super().__init__('teleop_keyboard')
        self.arm_pub = self.create_publisher(
            JointTrajectory, '/arm_controller/joint_trajectory', 10)
        self.joint_positions = [0.0, 0.0, 0.0, 0.0]
        self.gripper_position = 0.01
        self.joint_names = ['joint1', 'joint2', 'joint3', 'joint4']

        self.sub = self.create_subscription(
            JointState, '/joint_states', self.joint_state_cb, 10)
        self.initialized = False

    def joint_state_cb(self, msg):
        if self.initialized:
            return
        for i, name in enumerate(self.joint_names):
            if name in msg.name:
                idx = msg.name.index(name)
                self.joint_positions[i] = msg.position[idx]
        if 'gripper_left_joint' in msg.name:
            idx = msg.name.index('gripper_left_joint')
            self.gripper_position = msg.position[idx]
        self.initialized = True
        self.get_logger().info(f'현재 관절 위치 동기화 완료: {self.joint_positions}')

    def send_arm(self):
        msg = JointTrajectory()
        msg.joint_names = self.joint_names
        point = JointTrajectoryPoint()
        point.positions = list(self.joint_positions)
        point.time_from_start = Duration(sec=0, nanosec=500000000)
        msg.points = [point]
        self.arm_pub.publish(msg)

    def send_gripper(self):
        try:
            import subprocess
            pos = self.gripper_position
            subprocess.Popen([
                'ros2', 'action', 'send_goal',
                '/gripper_controller/gripper_cmd',
                'control_msgs/action/GripperCommand',
                f'{{command: {{position: {pos}, max_effort: 10.0}}}}'
            ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except Exception:
            pass


def get_key():
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        ch = sys.stdin.read(1)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old)
    return ch


def main():
    rclpy.init()
    node = TeleopKeyboard()

    # Wait for joint state sync
    print("관절 상태 동기화 중...")
    while not node.initialized:
        rclpy.spin_once(node, timeout_sec=0.1)

    print(INSTRUCTIONS)
    print(f"현재 위치: {[round(p, 3) for p in node.joint_positions]}")

    try:
        while True:
            key = get_key()
            changed = False

            if key == '1':
                node.joint_positions[0] += STEP; changed = True
            elif key == 'q':
                node.joint_positions[0] -= STEP; changed = True
            elif key == '2':
                node.joint_positions[1] += STEP; changed = True
            elif key == 'w':
                node.joint_positions[1] -= STEP; changed = True
            elif key == '3':
                node.joint_positions[2] += STEP; changed = True
            elif key == 'e':
                node.joint_positions[2] -= STEP; changed = True
            elif key == '4':
                node.joint_positions[3] += STEP; changed = True
            elif key == 'r':
                node.joint_positions[3] -= STEP; changed = True
            elif key == 'o':
                node.gripper_position = min(node.gripper_position + GRIPPER_STEP, 0.019)
                node.send_gripper()
                print(f"그리퍼 열기: {node.gripper_position:.4f}")
            elif key == 'p':
                node.gripper_position = max(node.gripper_position - GRIPPER_STEP, -0.01)
                node.send_gripper()
                print(f"그리퍼 닫기: {node.gripper_position:.4f}")
            elif key == 'h':
                node.joint_positions = [0.0, 0.0, 0.0, 0.0]
                changed = True
            elif key == '\x1b':  # ESC
                print("\n종료합니다.")
                break

            if changed:
                node.send_arm()
                print(f"Joint: {[round(p, 3) for p in node.joint_positions]}")

    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
