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
from machine import I2C

from PCA9670 import PCA9670


class RelayMatrixBoard:
    MAX_ROW = 4
    MAX_COL = 8
    rows = None  # type: list[PCA9670]

    def __init__(self, bus, slot, address=0x40):
        self.bus = bus  # type: I2C
        self.address = address  # type: int
        self.slot = slot  # type: int
        self.rows = [PCA9670(bus, address),
                     PCA9670(bus, address + 2),
                     PCA9670(bus, address + 4),
                     PCA9670(bus, address + 6)
                     ]

        self.open_all_relays()

    def open_all_relays(self):
        """
        """

        for row in self.rows:
            row.write(0)

    def int_to_rowcol(self, cross):
        row = cross // 100
        col = cross % 100
        assert self.MAX_ROW >= row >= 1
        assert self.MAX_COL >= col >= 1
        return row, col

    def connect(self, cross):
        """ Connects a crosspoint

        :param int cross: crosspoint as a 3-digit number (101...408)

        101- > row 0, col 0 (top left)
        202 -> row 1, col 1
        306 -> row 2, col 5
        408 -> row 3, col 7 (bottom right)
        """

        _row, col = self.int_to_rowcol(cross)
        _row = _row - 1
        col = (1 << (7 - (col - 1))) & 0xFF
        row = self.rows[_row]
        cols = row.read()
        row.write(cols | col)

    def disconnect(self, cross):
        """ Disconnects a crosspoint

        :param int cross: crosspoint as a 3-digit number (101...408)

        101- > row 0, col 0 (top left)
        202 -> row 1, col 1
        306 -> row 2, col 5
        408 -> row 3, col 7 (bottom right)
        """

        _row, col = self.int_to_rowcol(cross)
        _row = _row - 1
        col = 0xFF - ((1 << (7 - (col - 1))) & 0xFF)
        row = self.rows[_row]
        cols = row.read()
        row.write(cols & col)

    def query(self, cross):
        """ Returns a crosspoint status

        :param int cross: crosspoint as a 3-digit number (101...408)

        101- > row 0, col 0 (top left)
        202 -> row 1, col 1
        306 -> row 2, col 5
        408 -> row 3, col 7 (bottom right)
        """

        _row, col = self.int_to_rowcol(cross)
        _row = _row - 1
        col = (1 << (7 - (col - 1))) & 0xFF
        row = self.rows[_row]
        cols = row.read()

        return 1 if (cols & col) != 0 else 0
