/* GCD of two numbers by Euclid's method: replace (a, b) with (b, a % b) until b is 0 */
#include <stdio.h>

int main()
{
    int a, b, r;
    printf("Enter two numbers: ");
    scanf("%d %d", &a, &b);
    printf("GCD of %d and %d is ", a, b);
    while (b != 0) {
        r = a % b;
        a = b;
        b = r;
    }
    printf("%d\n", a);
    return 0;
}
