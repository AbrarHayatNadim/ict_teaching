#include <stdio.h>

typedef int Taka;                   /* a clearer word */
typedef struct { char name[8]; Taka price; } Item;
typedef int (*Rule)(int);           /* a rule: int in, int out */

int half(int n) { return n / 2; }

int main(void)
{
    Item tea = {"tea", 12};
    Rule sale = half;
    Taka now = sale(tea.price);

    printf("%s: %d taka\n", tea.name, now);
    return 0;
}
