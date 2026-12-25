/* Compare two numbers with if ... else if ... else */
#include <stdio.h>

int main()
{
    int n1 = 5, n2 = 7;
    if (n1 == n2)
        printf("Numbers are equal.\n");
    else if (n1 > n2)
        printf("n1 is greater than n2.\n");
    else
        printf("n1 is smaller than n2.\n");
    return 0;
}
