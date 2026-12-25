#include <stdio.h>

void swap(int *a, int *b)       /* two addresses */
{
    int spare = *a;

    *a = *b;
    *b = spare;
}

int main(void)
{
    int rice = 60, dal = 110;

    printf("before: %d %d\n", rice, dal);
    swap(&rice, &dal);
    printf("after:  %d %d\n", rice, dal);
    return 0;
}
