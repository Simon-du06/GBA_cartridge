#include "display.h"

void dinit(void)
{
    volatile u16 *hw_lcd_dispcnt_addr = (void *)0x04000000; // LCD Display Control
    // configure the LCD
    // - select mode 3 : full screen Video RAM
    // - select background 2 : required by the mode 3
    *hw_lcd_dispcnt_addr = 0x0403;
}

void dclear(color_t color)
{
    volatile u16 *hw_vram_addr = (void *)0x06000000;        // Video RAM
    // set Video RAM to color (automaticaly displayed on-screen)
    // - screen width : 240
    // - screen height : 160
    // - colors :
    // - red : 0x001f (5 bits)
    // - green : 0x03e0 (5 bits)
    // - bleue : 0x7c00 (5 bits)
    if ((i16)color < 0)
        return;
    for (u16 i = 0; i < D_WIDTH * D_HEIGHT; i++) {
        hw_vram_addr[i] = color;
    }
}