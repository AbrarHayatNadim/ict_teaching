#include <stdio.h>

enum { YARD = 1, PORCH = 2, KITCHEN = 4 };

int main(void)
{
    unsigned lamps = KITCHEN;       /* 100 */

    lamps = lamps | PORCH;          /* 110: switch on */
    printf("lamps = %u\n", lamps);
    if (lamps & KITCHEN)            /* is it on? */
        printf("kitchen is on\n");
    lamps = lamps & ~KITCHEN;       /* 010: switch off */
    printf("lamps = %u\n", lamps);
    lamps = lamps ^ YARD;           /* 011: flip */
    printf("lamps = %u\n", lamps);
    printf("5 << 1 = %d, 20 >> 2 = %d\n", 5 << 1, 20 >> 2);
    return 0;
}
