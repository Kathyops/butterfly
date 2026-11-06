import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    # 1. 获取你的包路径 butterfly_w
    package_path = get_package_share_directory('butterfly_w')
    
    # 2. 指向你真实的 URDF 文件 model.SLDASM.urdf
    urdf_path = os.path.join(package_path, 'urdf', 'model.SLDASM.urdf')

    # 3. 读取 URDF 内容（纯 URDF 不要用 xacro 解析）
    with open(urdf_path, 'r') as f:
        robot_description = f.read()

    return LaunchDescription([
        # 发布机器人模型
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': robot_description}],
            output='screen'
        ),
        # 发布关节滑动条
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
            output='screen'
        ),
        # 启动 RViz2
        Node(
            package='rviz2',
            executable='rviz2',
            output='screen'
        )
    ])