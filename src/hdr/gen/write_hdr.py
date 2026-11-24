from pathlib import Path
from src.hdr.common.constants import *
from src.hdr.common.check import *

def write_hdr(output_file, name):
    """Write a GBA header to the output file with the given name."""
    
    if name:
        game_title = name[:12].ljust(12, '\0')
    else:
        game_title = Path(output_file.name).stem[:12].ljust(12, '\0')

    entry_point = 0xea000000
    nintendo_logo = NINTENDO_LOGO
    game_code = "BTSP"
    maker_code = "01"
    main_unit_code = 0x00
    fixed_value = 0x96
    unit_code = 0x00
    device_type = 0x00
    reserved = bytes(7)
    software_version = 0x00

    raw = (
        entry_point.to_bytes(4, byteorder='little') +
        nintendo_logo +
        game_title.encode('ascii') +
        game_code.encode('ascii') +
        maker_code.encode('ascii') +
        bytes([main_unit_code]) +
        bytes([fixed_value]) +
        bytes([unit_code]) +
        bytes([device_type]) +
        reserved +
        bytes([software_version])
    )
    checksum = calculate_checksum(raw)
    output_file.write(raw + bytes([checksum]) + bytes(2))