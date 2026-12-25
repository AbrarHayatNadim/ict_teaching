#include <stdio.h>

int main(void)
{
    const int DAYS = 31;        /* locked */
    int stock = 10;
    int total;                  /* no value yet: rubbish */

    stock = stock - 1;
    /* DAYS = 30;  the compiler would refuse this */
    total = stock * DAYS;
    printf("%d a day, %d a month\n", stock, total);
    return 0;
}
