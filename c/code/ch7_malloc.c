#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    int n = 0, i, total = 0;
    int *marks;

    if (scanf("%d", &n) != 1 || n < 1)
        return 1;
    marks = malloc(n * sizeof *marks);  /* borrow n boxes */
    if (marks == NULL)
        return 1;
    for (i = 0; i < n; i++) {
        if (scanf("%d", &marks[i]) != 1)
            marks[i] = 0;
        total += marks[i];
    }
    printf("average %.1f\n", (double) total / n);
    free(marks);                        /* give them back */
    marks = NULL;
    return 0;
}
