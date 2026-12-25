#include <stdio.h>

int step = 0;

int next(void)
{
    return ++step;
}

int main(void)
{
    int a, b;

    /* implementation-defined: read it, don't guess */
    printf("int has %d bytes here\n", (int) sizeof(int));

    /* f(next(), next()) : the order would be open.
       Two lines make it certain. */
    a = next();
    b = next();
    printf("%d then %d\n", a, b);

    /* a[10] in an array of 5: undefined, never do it */
    return 0;
}
