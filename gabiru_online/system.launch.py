from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import ExecuteProcess
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    
    return LaunchDescription([
  
        Node(
            package='gabiru_best_path',
            executable='best_path_node',
            name='best_path_node',
            output='screen'
        ),
        
        # Nodo Pure Pursuit
        Node(
            package='gabiru_pure_pursuit',
            executable='pure_pursuit_node',
            name='pure_pursuit_node',
            output='screen',
            parameters=[
                {'wheelbase': 0.16}  # TurtleBot3 Burger (0.33 para Waffle)
            ]
        )
    ])