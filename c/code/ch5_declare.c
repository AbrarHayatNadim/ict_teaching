#include <stdio.h>

int twice(int n) { return 2 * n; }

int main(void)
{
    int x = 1, y = 2, z = 3;
    int row[3] = {7, 8, 9};

    int *a[3] = {&x, &y, &z};   /* array of 3 pointers */
    int (*b)[3] = &row;         /* one pointer to a row */
    int (*f)(int) = twice;      /* pointer to a function */

    printf("%d\n", *a[1]);
    printf("%d\n", (*b)[1]);
    printf("%d\n", f(8));
    return 0;
}
