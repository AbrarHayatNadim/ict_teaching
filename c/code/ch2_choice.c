#include <stdio.h>

int main(void)
{
    int raining = 1, a = 7, b = 12, big, n;

    printf("take the %s\n", raining ? "umbrella" : "sunglasses");
    big = a > b ? a : b;
    printf("bigger: %d\n", big);
    for (n = 1; n <= 2; n++)
        printf("%d message%s\n", n, n == 1 ? "" : "s");
    return 0;
}
