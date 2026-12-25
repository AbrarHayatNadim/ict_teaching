#include <stdio.h>

int main(void)
{
    int c;                      /* int, so that EOF fits */

    c = getchar();
    while (c != EOF) {
        putchar(c);
        c = getchar();
    }
    return 0;
}
