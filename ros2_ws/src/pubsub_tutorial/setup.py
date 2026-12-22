from glob import glob
import os

from setuptools import find_packages, setup

package_name = 'pubsub_tutorial'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'),
            glob(os.path.join('launch', '*.launch.py'))),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Workshop Author',
    maintainer_email='workshop@ros2.dev',
    description='ROS 2 Humble Python publisher and subscriber tutorial',
    license='MIT',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'publisher_node = pubsub_tutorial.publisher_node:main',
            'subscriber_node = pubsub_tutorial.subscriber_node:main',
        ],
    },
)
