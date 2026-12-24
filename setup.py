# Copyright 2026 Yuusyou Mihara
# SPDX-License-Identifier: BSD-3-Clause

from setuptools import find_packages, setup

package_name = 'sensor_median_filter'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Yuusyou Mihara',
    maintainer_email='s25c1109tg@chibatech.ac.jp',
    description='Median filter for sensor readings',
    license='BSD-3-Clause',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'median_filter = sensor_median_filter.median_filter:main'
        ],
    },
)
