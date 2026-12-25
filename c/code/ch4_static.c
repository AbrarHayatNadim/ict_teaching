#include <stdio.h>

int forgetful(void)
{
    int n = 0;                  /* new each time */
    n++;
    return n;
}

int remembers(void)
{
    static int n = 0;           /* set once, then kept */
    n++;
    return n;
}

int main(void)
{
    int i;

    for (i = 0; i < 3; i++) {
        printf("%d ", forgetful());
        printf("%d\n", remembers());
    }
    return 0;
}
