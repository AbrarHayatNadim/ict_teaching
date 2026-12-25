#include <stdio.h>

int main(void)
{
    int i;

    for (i = 1; i <= 5; i = i + 1)
        printf("7 x %d = %d\n", i, 7 * i);
    printf("i ended at %d\n", i);
    return 0;
}
