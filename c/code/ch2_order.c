#include <stdio.h>

int main(void)
{
    int a, b, c;

    a = 2 + 3 * 4;              /* * first */
    b = (2 + 3) * 4;            /* brackets first */
    c = 20 - 5 - 3;             /* left to right */
    printf("%d %d %d\n", a, b, c);
    a = b = 1;                  /* right to left */
    printf("%d %d\n", a, b);
    printf("%d\n", 1 + 1 == 2 && 3 > 2);
    return 0;
}
