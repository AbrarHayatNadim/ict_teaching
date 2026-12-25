#include <stdio.h>

int length(char s[])
{
    int i = 0;

    while (s[i] != '\0')
        i++;
    return i;
}

int main(void)
{
    char word[4] = "cha";       /* 3 letters + '\0' */

    printf("%s has %d letters\n", word, length(word));
    printf("It fills %d boxes\n", (int) sizeof word);
    return 0;
}
