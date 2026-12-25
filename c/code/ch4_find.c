#include <stdio.h>

int find(char text[], char word[]);     /* the helpers */
void show(int place);

int main(void)
{
    show(find("two cups", "cup"));
    show(find("tea", "cup"));
    return 0;
}

/* place where word starts in text, or -1 */
int find(char text[], char word[])
{
    int i, k;

    for (i = 0; text[i] != '\0'; i++) {
        for (k = 0; word[k] != '\0' && text[i + k] == word[k]; k++)
            ;
        if (word[k] == '\0')
            return i;
    }
    return -1;
}

void show(int place)
{
    if (place >= 0)
        printf("found at %d\n", place);
    else
        printf("not there\n");
}
