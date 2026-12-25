/* Even numbers from 2 to 20 with a while loop */
#include <stdio.h>

int main()
{
    int n = 2;
    while (n <= 20) {
        printf("%d ", n);
        n = n + 2;
    }
    printf("\n");
    return 0;
}
