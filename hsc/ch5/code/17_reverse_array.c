/* Reverse an array by swapping the first and last, second and second-last, ... */
#include <stdio.h>

int main()
{
    int ara[] = {10, 20, 30, 40, 50};
    int n = 5, i, temp;
    for (i = 0; i < n / 2; i++) {
        temp = ara[i];
        ara[i] = ara[n - 1 - i];
        ara[n - 1 - i] = temp;
    }
    for (i = 0; i < n; i++)
        printf("%d ", ara[i]);
    printf("\n");
    return 0;
}
