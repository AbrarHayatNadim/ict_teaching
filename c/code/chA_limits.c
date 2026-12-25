#include <stdio.h>
#include <limits.h>
#include <float.h>

int main(void)
{
    int n = INT_MAX;

    printf("char: %d bits, %d to %d\n", CHAR_BIT, SCHAR_MIN, SCHAR_MAX);
    printf("int: %d to %d\n", INT_MIN, INT_MAX);
    if (n > INT_MAX - 1)            /* look before you add */
        printf("no room for one more\n");
    printf("double: about %d digits\n", DBL_DIG);
    return 0;
}
