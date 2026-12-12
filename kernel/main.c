#include <stdbool.h>
#include "display.h"

void main(void)
{
    dinit();
    while (true) {
        dclear(C_RED);
    } 
}
