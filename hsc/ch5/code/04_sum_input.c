/* Read two integers with scanf and print their sum */
#include <stdio.h>

int main()
{
    int n1, n2;
    printf("Enter two numbers: ");
    scanf("%d %d", &n1, &n2);
    printf("Sum = %d\n", n1 + n2);
    return 0;
}
