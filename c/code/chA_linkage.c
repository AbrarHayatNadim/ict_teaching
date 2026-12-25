#include <stdio.h>

static int count = 0;       /* only this file knows it */

static void khoka(void)     /* a helper, hidden from other files */
{
    count++;
}

int served(void)            /* other files may call this one */
{
    khoka();
    return count;
}

int main(void)
{
    extern int served(void);

    served();
    printf("%d guests\n", served());
    return 0;
}
