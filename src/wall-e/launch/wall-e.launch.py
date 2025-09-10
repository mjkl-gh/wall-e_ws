import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription, Shutdown, DeclareLaunchArgument
from launch.substitutions import PathJoinSubstitution, LaunchConfiguration, TextSubstitution
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():
    joy_config = LaunchConfiguration('joy_config')
    joy_dev = LaunchConfiguration('joy_dev')
    publish_stamped_twist = LaunchConfiguration('publish_stamped_twist')
    config_filepath = LaunchConfiguration('config_filepath')
    
    return LaunchDescription([
        DeclareLaunchArgument('joy_vel', default_value='cmd_vel'),
        DeclareLaunchArgument('joy_config', default_value='xbox'),
        DeclareLaunchArgument('joy_dev', default_value='0'),
        DeclareLaunchArgument('publish_stamped_twist', default_value='false'),
        DeclareLaunchArgument('config_filepath', default_value=[
            TextSubstitution(text=os.path.join(
                get_package_share_directory('wall-e'), 'config', '')),
            joy_config, TextSubstitution(text='.config.yaml')]),

        Node(
            package='joy', executable='joy_node', name='joy_node',
            parameters=[{
                'device_id': joy_dev,
                'deadzone': 0.3,
                'autorepeat_rate': 10.0,
                'coalesce_interval_ms': 10,
            }, config_filepath],
            on_exit=Shutdown(),
            ),
        Node(
            package='teleop_twist_joy', executable='teleop_node',
            name='teleop_twist_joy_node',
            parameters=[config_filepath, {'publish_stamped_twist': publish_stamped_twist}],
            remappings={('/cmd_vel', LaunchConfiguration('joy_vel'))},
            on_exit=Shutdown(),
            ),
        Node(
            package='micro_ros_agent',
            namespace='walle',
            executable='micro_ros_agent',
            output='screen',
            name='micro_ros_agent',
            arguments=['serial', '--dev', '/dev/ttyAMA0', '--baudrate', '3000000'],
            on_exit=Shutdown(),
        ),
    ])
