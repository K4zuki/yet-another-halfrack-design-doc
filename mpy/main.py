import sys

from RelayMatrixHost import RelayMatrixHost

gets = sys.stdin.readline
pico = RelayMatrixHost()

while True:
    line = gets().strip()
    if len(line) > 0:
        for _line in line.split(";"):
            pico.parse_and_process(_line)
