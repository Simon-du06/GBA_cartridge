# Simple makefile for assembling and linking a GBA program inspired from my cartridge project.
CC              := arm-none-eabi-gcc
OBJCOPY         := arm-none-eabi-objcopy
FIX             := ./cartridge hdr gen

PROJECT_NAME    := test
KERNEL_DIR      := kernel
BUILD_DIR       := build
OUTPUT          := $(BUILD_DIR)/$(PROJECT_NAME)
ROOT_ROM        := $(PROJECT_NAME).gba
LDSCRIPT        := $(KERNEL_DIR)/gba.ld

EMULATOR_DIR    := emulator

SRC_FILES       := $(KERNEL_DIR)/src/boot/bootstrap.S \
                   $(KERNEL_DIR)/main.c \
                   $(KERNEL_DIR)/src/drivers/display.c

CFLAGS          := -mcpu=arm7tdmi -mlittle-endian -nostdlib -I $(KERNEL_DIR)/include -T $(LDSCRIPT)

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

emu: all
	cargo run --manifest-path $(EMULATOR_DIR)/Cargo.toml -- --rom $(ROOT_ROM)

clean:
	rm -rf $(BUILD_DIR)

fclean: clean
	rm -f $(ROOT_ROM)

re: fclean all

print-%: ; @echo $* = $($*)

.PHONY: all clean fclean re emu
