#include <stdio.h>

int main(void)
{
    int n = 0, filled, d, m, y;
    char what[10];
    double price;

    filled = scanf("%d %9s %lf", &n, what, &price);
    printf("filled %d: %d %s at %.2f\n", filled, n, what, price);

    filled = scanf("%d", &n);           /* but "four" comes */
    printf("filled %d, n is still %d\n", filled, n);

    sscanf("25/12/2026", "%d/%d/%d", &d, &m, &y);
    printf("day %d, month %d, year %d\n", d, m, y);
    return 0;
}
