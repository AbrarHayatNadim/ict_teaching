/* continue skips one turn; break leaves the loop */
#include <stdio.h>

int main()
{
    int i;
    for (i = 1; i <= 5; i++) {
        if (i == 1) continue;   /* 1 is skipped */
        printf("%d", i);
    }
    printf("\n");
    for (i = 0; i < 10; i++) {
        if (i == 5) break;      /* stop at 5 */
        printf("%d ", i);
    }
    printf("\n");
    return 0;
}
