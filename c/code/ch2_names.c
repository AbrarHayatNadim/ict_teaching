#include <stdio.h>

int main(void)
{
    int rice_kg = 3;
    int Rice_kg = 8;            /* capital R: another tin */
    int price_per_kg = 60;

    printf("small r: %d kg\n", rice_kg);
    printf("big R:   %d kg\n", Rice_kg);
    printf("cost: %d taka\n", rice_kg * price_per_kg);
    return 0;
}
