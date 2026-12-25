#include <stdio.h>

int main(void)
{
    int rice=60;            /* five tokens: int rice = 60 ; */
    int a = 5, b = 2, c;

    c = a++ + b;            /* spaces make it easy to read */
    printf("%d %d\n", c, a);
    c = a+++b;              /* read as a++ + b, not a + ++b */
    printf("%d %d %d\n", c, a, b);
    printf("%d\n", rice);
    return 0;
}
