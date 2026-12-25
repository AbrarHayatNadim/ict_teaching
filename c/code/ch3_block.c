#include <stdio.h>

int main(void)
{
    int friday = 1, shirts = 4;

    if (friday) {               /* three jobs in one block */
        printf("wash %d shirts\n", shirts);
        printf("dry\n");
        shirts = 0;
    }
    printf("%d left to wash\n", shirts);
    return 0;
}
