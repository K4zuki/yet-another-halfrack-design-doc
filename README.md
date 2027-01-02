# ぼくがかんがえたさいきょうの ハーフラックマウントシステム

MISUMI x TAMIYA 210mm rack mount design document

## Hardware design

Currently there are two designs in `pcb` directory:

- Host microcontroller (Raspberry Pi pico/pico 2) and I2C hub combined board
- 5V power distribution board

## Software design

### Micropython code base in `mpy` directory:

- `PCA9670.py`: controls `PCA9670` I2C IO expander
- `PCA9547.py`: controls `PCA9547` I2C bus multiplexer
- `RelayMatrixBoard.py`: a 4-row 8-column relay matrix board controller (wraps 4x PCA9670)
- `RelayMatrixHost.py`: parse and process SCPI commands; handles up to 8x `RelayMatrixBoard`; inherits
  `uscpi.MicroScpiDevice` class

### Requires to install `uscpi` library

- `mpremote mip install github:k4zuki/pipico-micropython-scpi`
- See also: <https://github.com/K4zuki/pipico-micropython-scpi>

## Documentation (mainly for my own reference)

- [C109](https://github.com/K4zuki/yet-another-halfrack-design-doc/releases/tag/c109.rc5) is an
  _incomplete_ document about this project.
