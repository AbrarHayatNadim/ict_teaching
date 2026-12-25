#include <stdio.h>
#include <stdlib.h>

int by_size(const void *a, const void *b)
{
    return *(const int *) a - *(const int *) b;
}

void goodbye(void)
{
    printf("goodbye\n");
}

int main(void)
{
    int sorted[4] = {10, 20, 30, 40}, want = 30, *found;
    char *rest;
    long n = strtol("12kg", &rest, 10);

    atexit(goodbye);                    /* for the very end */
    printf("%ld, then \"%s\"\n", n, rest);
    found = bsearch(&want, sorted, 4, sizeof(int), by_size);
    printf("30 is at %d\n", (int) (found - sorted));
    return 0;
}
