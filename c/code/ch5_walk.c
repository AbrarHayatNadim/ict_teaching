#include <stdio.h>

int sum(int *p, int n)          /* first box, and how many */
{
    int total = 0;

    while (n-- > 0)
        total += *p++;          /* look, then one step on */
    return total;
}

int main(void)
{
    int a[4] = {10, 20, 30, 40};

    printf("%d and %d\n", a[2], *(a + 2));
    printf("all: %d\n", sum(a, 4));
    printf("last two: %d\n", sum(a + 2, 2));
    return 0;
}
