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

color_t dgetpixel(int x, int y)
{
    volatile u16 *hw_vram_addr = (void *)0x06000000;        // Video RAM   
    
    if ((x < 0 || x >= D_WIDTH) || (y < 0 || y >= D_HEIGHT))
        return C_NONE;
    return (color_t)hw_vram_addr[y * D_WIDTH + x];
}

void dpixel(int x, int y, color_t color)
{
    volatile u16 *hw_vram_addr = (void *)0x06000000;        // Video RAM  
    bool invert = false; 
    
    if ((x < 0 || x >= D_WIDTH) || (y < 0 || y >= D_HEIGHT)
        || color == (color_t)C_NONE)
        return;
    if (color == (color_t)C_INVERT)
        invert = true;
    hw_vram_addr[y * D_WIDTH + x] = invert ? hw_vram_addr[y * D_WIDTH + x] ^ 0x7FFF : color;
}

void drect(int x1, int y1, int x2, int y2, color_t color)
{
    volatile u16 *hw_vram_addr = (void *)0x06000000;        // Video RAM
    bool invert = false; 

    if ((x1 < 0 || x1 >= D_WIDTH) ||
        (x2 < 0 || x2 >= D_WIDTH) ||
        (y1 < 0 || y1 >= D_HEIGHT) ||
        (y2 < 0 || y2 >= D_HEIGHT) ||
        color == (color_t)C_NONE)
        return;
    if (color == (color_t)C_INVERT)
        invert = true;
    for (u16 j = y1; j <= y2; j++) {
        for (u16 i = x1; i <= x2; i++)
            hw_vram_addr[j * D_WIDTH + i] = invert ? hw_vram_addr[j * D_WIDTH + i] ^ 0x7FFF : color;
    }
}
