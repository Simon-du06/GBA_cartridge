#include <stdbool.h>
#include "display.h"

void main(void)
{
    dinit();
    dclear(C_RED);
    drect(50, 50, 100, 100, C_BLUE);
    while (true) {
        ;
    } 
}
