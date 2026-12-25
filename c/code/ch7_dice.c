#include <stdio.h>
#include <stdlib.h>
#include <math.h>

int main(void)
{
    int round, i, dice;

    printf("side of a 49 m2 field: %.1f\n", sqrt(49.0));
    printf("2 to the 10: %.0f\n", pow(2, 10));
    for (round = 1; round <= 2; round++) {
        srand(7);               /* the same seed each time */
        for (i = 0; i < 3; i++) {
            dice = rand() % 6 + 1;
            printf("%d ", dice);
        }
        putchar('\n');
    }
    return 0;
}
