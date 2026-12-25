#include <stdio.h>

#define BAD(x)  x * x
#define GOOD(x) ((x) * (x))
#define SHOW(e) printf(#e " = %d\n", e)   /* # makes text */
#define BIG 1

int main(void)
{
    SHOW(BAD(2 + 1));           /* 2 + 1 * 2 + 1 */
    SHOW(GOOD(2 + 1));
#if BIG
    printf("this line stays\n");
#else
    printf("this line is left out\n");
#endif
#ifdef DEBUG
    printf("only when DEBUG is defined\n");
#endif
    return 0;
}
