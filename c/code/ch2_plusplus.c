#include <stdio.h>

int main(void)
{
    int n = 5, m = 5, x, y;

    x = n++;                    /* take 5, then n is 6 */
    y = ++m;                    /* m is 6 first, then take */
    printf("x = %d, n = %d\n", x, n);
    printf("y = %d, m = %d\n", y, m);
    n--;
    printf("n is %d again\n", n);
    return 0;
}
