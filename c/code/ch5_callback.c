#include <stdio.h>
#include <stdlib.h>

int cheap_first(const void *a, const void *b)
{
    return *(const int *) a - *(const int *) b;
}

int dear_first(const void *a, const void *b)
{
    return *(const int *) b - *(const int *) a;
}

void show(int p[], int (*rule)(const void *, const void *))
{
    qsort(p, 3, sizeof p[0], rule);     /* hand over the rule */
    printf("%d %d %d\n", p[0], p[1], p[2]);
}

int main(void)
{
    int price[3] = {60, 20, 40};

    show(price, cheap_first);
    show(price, dear_first);
    return 0;
}
