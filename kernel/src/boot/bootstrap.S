.section .bootstrap, "ax"
.global _bootstrap

//---
// Code area
//---

// Bootstrap code, aggressively request a RED screen
// @notes
// - do not try this code on real hardware unless you want to destroy your
//   batteries life...
// - this code is located right after the CARTRIDGE header
// - no interruption handler setup...So, aggressively mask all possible
//   interrupt to avoid hardware crash
// - no stack setup, be careful
_bootstrap:
    // stack configuration
    ldr r13, =hw_wram_stack_addr
    ldr r13, [r13]

    //jump on main
    bl main

    // Waiting loop of death
death_loop:
    b death_loop
    nop

//---
// Data area
//---
.balign 4
hw_wram_stack_addr:
    .long 0x03007F00
