#include <stdio.h>

int main(void)
{
    /* days of each month: ordinary year, leap year */
    int days[2][4] = {
        {0, 31, 28, 31},
        {0, 31, 29, 31}
    };
    int leap, m, total;

    for (leap = 0; leap < 2; leap++) {
        total = 0;
        for (m = 1; m <= 3; m++)
            total += days[leap][m];
        printf("Jan to Mar: %d days\n", total);
    }
    return 0;
}
