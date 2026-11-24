from src.hdr.dump.validate import *
from src.hdr.common.constants import *

class Header:
    def __init__(self, entry_point, nintendo_logo, game_title, game_code, maker_code, fixed_value, unit_code, device_type, reserved, software_version, checksum, raw):
        self.entry_point = entry_point
        self.nintendo_logo = nintendo_logo
        self.game_title = game_title
        self.game_code = game_code
        self.maker_code = maker_code
        self.fixed_value = fixed_value
        self.unit_code = unit_code
        self.device_type = device_type
        self.reserved = reserved
        self.software_version = software_version
        self.checksum = checksum
        self.raw = raw

def parse(gba_files):
    header = gba_files.read(0xC0)

    if len(header) < 0xC0:
        raise ValueError("File is too short to contain a coorect header")

    entry_point = int.from_bytes(header[0x00:0x04], byteorder='little')
    nintendo_logo = header[0x04:0xA0]
    game_title = header[0xA0:0xAC].decode('ascii')
    game_code = header[0xAC:0xB0].decode('ascii')
    maker_code = header[0xB0:0xB2].decode('ascii')
    fixed_value = header[0xB2]
    unit_code = header[0xB3]
    device_type = header[0xB4]
    reserved = header[0xB5:0xBC]
    software_version = header[0xBC]
    checksum = header[0xBD]
    return Header(entry_point, nintendo_logo, game_title, game_code, maker_code, fixed_value, unit_code, device_type, reserved, software_version, checksum, header)

def get_opcode(entry_point):
    opcode = (entry_point >> 24) & 1
    mnemonic = "bl" if opcode == 1 else "b"

    off = entry_point & 0xFFFFFF
    target = off * 4 + 8
    return f"{mnemonic} {target:#x}"
