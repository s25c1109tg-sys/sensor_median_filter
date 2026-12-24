# SPDX-FileCopyrightText: 2026 Yuusyou Mihara
# Copyright 2026 Yuusyou Mihara
# SPDX-License-Identifier: BSD-3-Clause
#
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions are met:
#
#    * Redistributions of source code must retain the above copyright
#      notice, this list of conditions and the following disclaimer.
#
#    * Redistributions in binary form must reproduce the above copyright
#      notice, this list of conditions and the following disclaimer in the
#      documentation and/or other materials provided with the distribution.
#
#    * Neither the name of the Yuusyou Mihara nor the names of its
#      contributors may be used to endorse or promote products derived from
#      this software without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
# AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
# IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
# ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE
# LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR
# CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF
# SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS
# INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN
# CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)
# ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
# POSSIBILITY OF SUCH DAMAGE.

import time

import pytest
import rclpy
from rclpy.executors import SingleThreadedExecutor
from rclpy.node import Node
from sensor_median_filter.median_filter import MedianFilter
from std_msgs.msg import Float64


@pytest.mark.parametrize(
    'window_size, expected',
    [
        (5, [10.0, 10.5, 11.0, 11.5, 12.0]),
        (3, [10.0, 10.5, 11.0, 12.0, 13.0]),
    ],
)
def test_filter(window_size, expected):
    rclpy.init(args=['--ros-args', '-p', f'window_size:={window_size}'])
    node = MedianFilter()
    probe = Node('median_filter_test')
    executor = SingleThreadedExecutor()
    received = []

    publisher = probe.create_publisher(Float64, '/sensor/raw', 10)
    probe.create_subscription(
        Float64, '/sensor/filtered',
        lambda msg: received.append(msg.data), 10
    )
    executor.add_node(node)
    executor.add_node(probe)

    def wait_until(condition):
        deadline = time.monotonic() + 10
        while not condition():
            if time.monotonic() >= deadline:
                pytest.fail('Timed out waiting for ROS messages')
            executor.spin_once(timeout_sec=0.05)

    try:
        wait_until(lambda: publisher.get_subscription_count() > 0)
        wait_until(lambda: node.publisher.get_subscription_count() > 0)

        for index, value in enumerate([10, 11, 100, 12, 13], start=1):
            publisher.publish(Float64(data=float(value)))
            wait_until(lambda: len(received) >= index)

        assert received == pytest.approx(expected)
    finally:
        executor.shutdown()
        probe.destroy_node()
        node.destroy_node()
        rclpy.try_shutdown()
