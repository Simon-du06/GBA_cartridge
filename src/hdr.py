def parse(gba_files):
    header = gba_files.read(0xC0)

    if len(header) < 0xC0:
        raise ValueError("File is too short to contain a coorect header")
    
    entry_point_= header[0x00:0x03].hex()
    nintendo_logo = header[0x04:0x9F].hex()
    game_title = header[0xA0:0xAB].decode('ascii')
    game_code = header[0xAC:0xAF].decode('ascii')
    maker_code = header[0xB0:0xB1].decode('ascii')
    fixed_value = hex(header[0xB2])
    unit_code = hex(header[0xB3])
    device_type = hex(header[0xB4])
    reserved = header[0xB5:0xBB].hex()
    software_version = hex(header[0xBC])
    checksum = hex(header[0xBD])
    
    

    

