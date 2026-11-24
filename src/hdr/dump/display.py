from src.hdr.dump.validate import *
from src.hdr.common.constants import *
from src.hdr.dump.parsing import *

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
            "status": "valid" if validate_nintendo_logo(header.nintendo_logo) else "invalid",
            "debugging": "enabled" if is_debugging(header.nintendo_logo) else "disabled"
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
            "rom": f"{header.checksum:02x}",
            "our": f"{checksum[1]:02x}"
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
