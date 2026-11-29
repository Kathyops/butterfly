import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
import xacro


def generate_launch_description():
    # 包名是 butterfly_w
    package_path = get_package_share_directory('butterfly_w')
    
    # 文件名是 URDF.urdf
    urdf_path = os.path.join(package_path, 'urdf', 'URDF.urdf')
    
    # 解析 URDF
    robot_description = xacro.process_file(urdf_path).toxml()

    return LaunchDescription([
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': robot_description}],
            output='screen',
        ),
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            output='screen',
        )
    ])