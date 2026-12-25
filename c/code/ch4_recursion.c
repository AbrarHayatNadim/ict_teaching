#include <stdio.h>

int factorial(int n)
{
    if (n <= 1)                 /* the stopping point */
        return 1;
    return n * factorial(n - 1);
}

void digits(int n)              /* print 409 digit by digit */
{
    if (n / 10)
        digits(n / 10);
    putchar(n % 10 + '0');
}

int main(void)
{
    printf("3! = %d\n", factorial(3));
    digits(409);
    putchar('\n');
    return 0;
}
