/* do-while runs the body at least once, then checks the condition */
#include <stdio.h>

int main()
{
    int n = 1;
    do {
        printf("%d ", n);
        n++;
    } while (n <= 10);
    printf("\n");
    return 0;
}
