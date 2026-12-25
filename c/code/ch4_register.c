#include <stdio.h>

int main(void)
{
    register int i;             /* used in every round */
    int sum = 0;

    for (i = 1; i <= 4; i++)
        sum += i;
    /* &i is not allowed: a register has no address */
    printf("sum: %d\n", sum);
    return 0;
}
