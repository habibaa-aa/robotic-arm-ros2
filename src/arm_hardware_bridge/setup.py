from setuptools import find_packages, setup
import glob
import os

package_name = 'arm_hardware_bridge'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        (
            'share/ament_index/resource_index/packages',
            ['resource/' + package_name]
        ),
        (
            'share/' + package_name,
            ['package.xml', 'README.md']
        ),
        (
            os.path.join('share', package_name, 'firmware'),
            glob.glob('firmware/*')
        ),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='habiba-mohammed',
    maintainer_email='haelnakaa@gmail.com',
    description='ROS 2 to Arduino hardware communication bridge',
    license='Apache-2.0',
    extras_require={
        'test': ['pytest'],
    },
    entry_points={
        'console_scripts': [
            'serial_bridge = arm_hardware_bridge.serial_bridge:main',
            'trajectory_publisher = arm_hardware_bridge.trajectory_publisher:main',
        ],
    },
)
