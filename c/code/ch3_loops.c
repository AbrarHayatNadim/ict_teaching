#include <stdio.h>
#include <string.h>

int main(void)
{
    int litres = 0, i, j;
    char word[] = "cha", c;

    while (litres < 3)          /* wait until it is full */
        litres++;
    printf("%d litres\n", litres);

    /* turn the word round: two counters in one for */
    for (i = 0, j = strlen(word) - 1; i < j; i++, j--) {
        c = word[i];
        word[i] = word[j];
        word[j] = c;
    }
    printf("backwards: %s\n", word);
    return 0;
}
