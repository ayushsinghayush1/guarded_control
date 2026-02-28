from setuptools import setup
import os
from glob import glob

package_name = 'guarded_control'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob(os.path.join('launch', '*launch.py'))),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ayush',
    maintainer_email='ayush@todo.todo',
    description='VLA to RL Guarded Control',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'supervisor = guarded_control.behavior_tree_node:main',
            'mock_vla = guarded_control.mock_vla_node:main',
            'rl_policy = guarded_control.rl_policy_node:main',
        ],
    },
)
