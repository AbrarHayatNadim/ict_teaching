#include <stdio.h>

int main(void)
{
    int milk[3];                /* boxes 0, 1 and 2 */
    int i, sum = 0;

    milk[0] = 5;
    milk[1] = 7;
    milk[2] = 6;
    for (i = 0; i < 3; i++)
        sum = sum + milk[i];
    printf("%d litres in 3 days\n", sum);
    return 0;
}
