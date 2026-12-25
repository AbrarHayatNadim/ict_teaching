#include <stdio.h>

int main(void)
{
    int mangoes = 17, children = 3;
    int each, left, year = 2028;

    each = mangoes / children;
    left = mangoes % children;
    printf("%d each, %d left over\n", each, left);
    printf("2 + 3 * 4 = %d\n", 2 + 3 * 4);
    if (year % 4 == 0 && (year % 100 != 0 || year % 400 == 0))
        printf("%d is a leap year\n", year);
    return 0;
}
