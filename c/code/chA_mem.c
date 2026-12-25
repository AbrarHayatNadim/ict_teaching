#include <stdio.h>
#include <string.h>

int main(void)
{
    char row[6] = "ABC";
    char list[] = "tea,milk,sugar";
    int a[3] = {4, 5, 6}, b[3];
    char *word;

    memmove(row + 1, row, 4);       /* overlapping, still safe */
    row[0] = 'Z';
    printf("%s\n", row);

    memcpy(b, a, sizeof a);
    printf("same: %s\n", memcmp(a, b, sizeof a) == 0 ? "yes" : "no");

    for (word = strtok(list, ","); word; word = strtok(NULL, ","))
        printf("[%s]", word);
    putchar('\n');
    return 0;
}
