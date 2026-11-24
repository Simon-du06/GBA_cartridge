from src.dump.constants import NINTENDO_LOGO

def validate_entry_point(entry_point):
    valid = (entry_point & 0xFE000000) == 0xEA000000
    return valid

def validate_nintendo_logo(logo):
    return logo == NINTENDO_LOGO

def is_debugging(logo):
    return logo[0x9c - 0x04] == 0xA5

def validate_fixed_value(value):
    return value == 0x96

def validate_reserved(reserved):
    return all(x == 0 for x in reserved)

def validate_checksum(raw_head, checksum):
    check = 0x00

    for i in raw_head[0x0A0:0xBD]:
        check = check - i
    check = check - 0x19 & 0xFF
    return check == checksum, check