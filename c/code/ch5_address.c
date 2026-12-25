#include <stdio.h>

int main(void)
{
    int x = 5, y = 7;
    int *p;                     /* p will hold an address */

    p = &x;                     /* the address of x */
    printf("inside: %d\n", *p);
    *p = 9;                     /* change x through p */
    printf("x is %d\n", x);
    p = &y;                     /* now look at y */
    *p = *p + 1;
    printf("x is %d, y is %d\n", x, y);
    return 0;
}
