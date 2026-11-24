MAKER_CODES = {
    "01": "Nintendo",
    "08": "Capcom",
    "0A": "Jaleco",
    "13": "Electronic Arts (Japan)",
    "18": "Hudson Soft",
    "28": "Kemco",
    "41": "Ubisoft",
}

DATE_CODES = {
    "A": "2001..2003 (old)",
    "B": "2003.. (new)",
    "C": "Not used yet",
}

DESTINATION_CODES = {
    "J": "Japan",
    "E": "USA/English",
    "P": "Europe/Elsewhere",
    "F": "French",
}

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
    nintendo_logo = header[0x04:0xA0].hex()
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

def validate_entry_point(entry_point):
    valid = (entry_point & 0xFE000000) == 0xEA000000
    return valid

def get_opcode(entry_point):
    opcode = (entry_point >> 24) & 1
    mnemonic = "bl" if opcode == 1 else "b"

    off = entry_point & 0xFFFFFF
    target = off * 4 + 8
    return f"{mnemonic} {target:#x}"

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


def build_display_data(header: Header):
    checksum = validate_checksum(header.raw, header.checksum)

    return {
        "entry": {
            "valid": ("valid" 
                if validate_entry_point(header.entry_point)
                else "invalid"),
            "raw": hex(header.entry_point),
            "opcode": get_opcode(header.entry_point)
        },

        "nintendo logo": {
            "status": None,
            "debugging": None
        },

        "game title": header.game_title,

        "game code": {
            "code": header.game_code,
            "date": DATE_CODES.get(header.game_code[0], "Unknown Date"),
            "language": DESTINATION_CODES.get(header.game_code[3], "Specific Language")
        },

        "maker code": {
            "id": header.maker_code,
            "developer": MAKER_CODES.get(header.maker_code, "Unknown")
        },

        "fixed value": ("valid (96h)" 
            if validate_fixed_value(header.fixed_value) 
            else "invalid"
        ),

        "unit code": f"{header.unit_code:02x}",

        "device type": f"{header.device_type:02x}h",

        "reserved": ("valid"
            if validate_reserved(header.reserved)
            else "invalid"
        ),

        "software ver": f"{header.software_version:02x}h",

        "checksum": {
            "valid": ("valid" 
                if checksum[0]
                else "invalid"
            ),
            "rom": header.checksum,
            "our": checksum[1]
        }
    }

def print_tree(data, prefix="", file=""):
    elements = list(data.items())
    elbow = "└──"
    pipe = "│  "
    tee = "├──"
    blank = "   "

    if file:
        print(file)
    for i, (key, value) in enumerate(elements):
        last = i == len(data) - 1

        branch = elbow if last else tee

        if isinstance(value, dict):
            print(prefix + branch + " " + key + ":")
            new_prefix = prefix + (blank if last else pipe)

            print_tree(value, new_prefix)
        else:
            print(prefix + branch + f" {key}: {value}")
