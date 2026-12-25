#include <stdio.h>

double to_number(char s[]);     /* gives back a double */

int main(void)
{
    double price = to_number("3.5");

    printf("two cost %.1f\n", price * 2);
    return 0;
}

double to_number(char s[])
{
    double value = 0, part = 1;
    int i;

    for (i = 0; s[i] >= '0' && s[i] <= '9'; i++)
        value = 10 * value + (s[i] - '0');
    if (s[i] == '.')
        i++;
    for (; s[i] >= '0' && s[i] <= '9'; i++) {
        value = 10 * value + (s[i] - '0');
        part *= 10;             /* remember the point */
    }
    return value / part;
}
