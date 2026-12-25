#include <stdio.h>

int main(void)
{
    /* 1 good, 0 rotten, -1 snake */
    int row[] = {1, 0, 1, -1, 1};
    int i, taken = 0;

    for (i = 0; i < 5; i++) {
        if (row[i] == 0)
            continue;           /* skip this one */
        if (row[i] < 0)
            break;              /* run! */
        taken++;
    }
    printf("took %d, stopped at %d\n", taken, i);
    return 0;
}
