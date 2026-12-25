#include <stdio.h>

#define SHOW(x)     printf("line %d: " #x " = %d\n", __LINE__, x)
#define NAME(a, b)  a ## b

#if __STDC__ != 1
#error "This needs a standard C compiler"
#endif

int main(void)
{
    int rice = 60;
    int NAME(day, 1) = 7;       /* makes the name day1 */

    SHOW(rice);
    SHOW(rice / 4);
    SHOW(day1);
    return 0;
}
