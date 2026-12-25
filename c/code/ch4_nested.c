#include <stdio.h>

int main(void)
{
    int x = 5;

    printf("outside: %d\n", x);
    {
        int price = 9;          /* lives only in this block */
        x = x + price;
        printf("inside: %d\n", price);
    }
    for (int i = 0; i < 2; i++) /* i lives only in the loop */
        x++;
    printf("outside: %d\n", x);
    return 0;
}
