#include <stdio.h>

int main(void)
{
    int c, letters = 0, lines = 0, words = 0;
    int inside = 0;             /* 0 = outside a word */

    while ((c = getchar()) != EOF) {
        letters++;
        if (c == '\n')
            lines++;
        if (c == ' ' || c == '\n' || c == '\t')
            inside = 0;
        else if (inside == 0) {
            inside = 1;         /* a new word begins */
            words++;
        }
    }
    printf("%d lines, %d words, %d characters\n", lines, words, letters);
    return 0;
}
