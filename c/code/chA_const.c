#include <stdio.h>

int count(const char *s)        /* promise: s is only read */
{
    int n = 0;

    while (*s++)
        n++;
    return n;
}

int main(void)
{
    const int hours = 24;
    volatile int outside = 31;  /* read again every time */
    char name[] = "Rina";

    outside = outside + 2;
    printf("%d hours, %d degrees\n", hours, outside);
    printf("%s has %d letters\n", name, count(name));
    return 0;
}
