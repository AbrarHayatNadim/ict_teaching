#include <stdio.h>
#include <ctype.h>

/* try:  ./lower < names.txt > small.txt */
int main(void)
{
    int c;

    while ((c = getchar()) != EOF)
        putchar(tolower(c));
    return 0;
}
