#include <stdio.h>

int count_on(unsigned n)            /* how many bits are 1? */
{
    int on = 0;

    while (n != 0) {
        on += n & 1;                /* add the last bit */
        n >>= 1;                    /* slide right */
    }
    return on;
}

int main(void)
{
    int box = 100;

    box += 50;
    box -= 30;
    box *= 2;
    printf("cash box: %d\n", box);
    printf("13 has %d bits on\n", count_on(13));
    return 0;
}
