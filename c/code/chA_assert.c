#include <stdio.h>
#include <assert.h>

int share(int sweets, int children)
{
    assert(children > 0);       /* else: stop, with line number */
    return sweets / children;
}

int main(void)
{
    printf("%d each\n", share(12, 4));
    /* share(12, 0) would print something like:
       share.c:6: share: Assertion `children > 0' failed. */
    return 0;
}
