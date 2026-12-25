#include <stdio.h>

int main(void)
{
    int x = 7, a[3] = {1, 2, 4};
    int *p = &x;

    x = 9;                  /* a variable is a place */
    a[2] = 9;               /* a box is a place */
    *p = *p + 1;            /* where p points is a place */
    *(p == &x ? &a[0] : &a[1]) = 5;
    /* x + 1 = 5;              error: a sum is not a place */
    printf("%d %d %d\n", x, a[2], a[0]);
    return 0;
}
