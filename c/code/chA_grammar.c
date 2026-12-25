#include <stdio.h>

/* a tiny grammar:   sum     = product { + product }
                     product = digit { * digit }       */
const char *p = "2+3*4";

int product(void)
{
    int v = *p++ - '0';

    while (*p == '*') {
        p++;
        v *= *p++ - '0';
    }
    return v;
}

int sum(void)
{
    int v = product();

    while (*p == '+') {
        p++;
        v += product();
    }
    return v;
}

int main(void)
{
    printf("%d\n", sum());
    return 0;
}
