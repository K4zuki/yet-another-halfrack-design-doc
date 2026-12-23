"""
MIT License

Copyright (c) 2026 Kazuki Yamamoto

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

from collections import namedtuple
from machine import I2C, Pin
import time


class PCA9547:
    def __init__(self, bus, reset, address=0xE0):
        self.bus = bus  # type: I2C
        self.address = address >> 1  # type: int
        self.reset = reset  # type: Pin

        self.reset.init(mode=Pin.OUT, value=1)

        self.reset_device()
        self.deselect()

    def reset_device(self):
        """ Toggles the reset pin to force channel selection
        """

        self.reset.value(1)
        time.sleep_us(100)
        self.reset.value(0)
        time.sleep_us(100)
        self.reset.value(1)
        time.sleep_us(100)

    def write(self, data):
        """ Send a 8-bit data to device

        :param int data: writing data
        """

        data = data & 0x0F
        self.bus.writeto(self.address, bytes([data]))

    def read(self):
        """ Read data from device
        """

        data = self.bus.readfrom(self.address, 1)
        return int.from_bytes(data)

    def select(self, channel):
        """ Selects and connects a downstream bus

        :param int channel: downstream bus channel 0-7
        """

        channel = (channel & 0x07) | 0x08
        self.write(channel)

    def deselect(self):
        """ Disconnects all downstream bus
        """

        self.write(0x00)
