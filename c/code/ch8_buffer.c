#include <stdio.h>
#include <unistd.h>

char bucket[4];
int left = 0, at = 0, trips = 0;

int my_getchar(void)
{
    if (left == 0) {                    /* empty: one more trip */
        left = read(0, bucket, sizeof bucket);
        at = 0;
        trips++;
    }
    return left-- > 0 ? bucket[at++] : EOF;
}

int main(void)
{
    int c, letters = 0;

    while ((c = my_getchar()) != EOF)
        letters++;
    printf("%d letters, %d trips\n", letters, trips);
    return 0;
}
