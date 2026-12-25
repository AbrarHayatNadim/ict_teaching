#include <stdio.h>

int main(void)
{
    int i, sweet = 0;               /* a declaration */

    sweet = 1;                      /* expression */
    for (i = 1; i < 9; i++) {       /* loop + block */
        if (i == 2)                 /* choice */
            continue;               /* jump */
        switch (i) {
        case 3:                     /* label */
            printf("three, ");
            break;
        default:
            printf("%d, ", i);
        }
        if (i == 4)
            break;
    }
    printf("sweet %d\n", sweet);
    return 0;
}
