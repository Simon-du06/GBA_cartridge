# Simple makefile for assembling and linking a GBA program inspired from my cartridge project.
CC              := arm-none-eabi-gcc
OBJCOPY         := arm-none-eabi-objcopy
FIX             := ./cartridge hdr gen

PROJECT_NAME    := test
BUILD_DIR       := build
OUTPUT          := $(BUILD_DIR)/$(PROJECT_NAME)
ROOT_ROM        := $(PROJECT_NAME).gba
LDSCRIPT        := $(BUILD_DIR)/gba.ld

EMULATOR_DIR    := emulator

SRC_FILES       := $(BUILD_DIR)/bootstrap.S \
				$(BUILD_DIR)/main.c

CFLAGS          := -mcpu=arm7tdmi -mlittle-endian -nostdlib -T $(LDSCRIPT)

all: $(ROOT_ROM)

$(ROOT_ROM): $(OUTPUT).gba
	cp $< $@

$(OUTPUT).gba: $(OUTPUT).bin | $(BUILD_DIR)
	$(FIX) -o $@ -b $<

$(OUTPUT).bin: $(OUTPUT).elf | $(BUILD_DIR)
	$(OBJCOPY) -O binary $< $@

$(OUTPUT).elf: $(SRC_FILES) $(LDSCRIPT) | $(BUILD_DIR)
	$(CC) $(CFLAGS) -o $@ $(SRC_FILES)

$(BUILD_DIR):
	mkdir -p $@

emu : all
	cargo run --manifest-path $(EMULATOR_DIR)/Cargo.toml -- --rom $(ROOT_ROM)

clean:
	rm -rf $(OUTPUT).bin
	rm -rf $(OUTPUT).elf

fclean: clean
	rm -rf $(OUTPUT).gba
	rm -f $(ROOT_ROM)

re: fclean all

print-%: ; @echo $* = $($*)

.PHONY: all clean fclean re emu
