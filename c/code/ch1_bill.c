#include <stdio.h>

int main(void)
{
    int kg, price, total;       /* three empty tins */
    float each;

    kg = 3;
    price = 60;
    total = kg * price;
    printf("Total: %d taka\n", total);

    each = total / 4.0;         /* shared by 4 people */
    printf("Each: %.2f taka\n", each);
    printf("7 / 2 = %d\n", 7 / 2);
    return 0;
}
