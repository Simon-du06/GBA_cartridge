def calculate_checksum(raw_head):
    check = 0x00

    for i in raw_head[0x0A0:0xBD]:
        check = check - i
    check = check - 0x19 & 0xFF
    return check