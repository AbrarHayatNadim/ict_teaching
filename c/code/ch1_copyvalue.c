#include <stdio.h>

int add_ten(int n)
{
    n = n + 10;                 /* changes the copy only */
    return n;
}

int main(void)
{
    int x = 5;

    add_ten(x);
    printf("x is still %d\n", x);
    x = add_ten(x);             /* now we keep the answer */
    printf("x is now %d\n", x);
    return 0;
}
