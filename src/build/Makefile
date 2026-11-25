# Simple makefile for assembling and linking a GBA program inspired from my cartridge project.
CC              := arm-none-eabi-gcc
OBJCOPY         := arm-none-eabi-objcopy
FIX             := ./../../cartridge hdr gen

PROJECT_NAME    := test
BUILD_DIR       := build
OUTPUT          := $(BUILD_DIR)/$(PROJECT_NAME)
ROOT_ROM        := $(PROJECT_NAME).gba
LDSCRIPT        := gba.ld

SRC_FILES       := bootstrap.S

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

clean:
	rm -rf $(BUILD_DIR)

fclean: clean
	rm -f $(ROOT_ROM)

re: fclean all

print-%: ; @echo $* = $($*)

.PHONY: all clean fclean re
