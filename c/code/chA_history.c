#include <stdio.h>

double half(double x);          /* the prototype: wants a double */

int main(void)
{
    /* 5 is an int. Thanks to the prototype it becomes 5.0.
       In 1978 C it would have arrived as nonsense. */
    printf("%.1f\n", half(5));
    printf("standard: %ld\n", __STDC_VERSION__);
    return 0;
}

double half(double x)
{
    return x / 2;
}
