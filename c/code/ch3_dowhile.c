#include <stdio.h>

int main(void)
{
    int n = 407, digits = 0;

    do {                        /* even 0 has one digit */
        digits++;
        n /= 10;
    } while (n > 0);
    printf("407 has %d digits\n", digits);

    n = 0; digits = 0;
    do {
        digits++;
        n /= 10;
    } while (n > 0);
    printf("0 has %d digit\n", digits);
    return 0;
}
