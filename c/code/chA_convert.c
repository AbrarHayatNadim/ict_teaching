#include <stdio.h>

int main(void)
{
    int three = 3, minus = -1;
    unsigned int one = 1;
    unsigned char small;

    printf("%.1f\n", three + 0.5);
    printf("7/2 = %d, 7/2.0 = %.1f\n", 7 / 2, 7 / 2.0);
    if ((unsigned int) minus > one)     /* -1 becomes huge */
        printf("-1 as unsigned: %u\n", (unsigned int) minus);
    small = (unsigned char) 300;        /* only 0..255 fits */
    printf("300 in a char: %d\n", small);
    return 0;
}
