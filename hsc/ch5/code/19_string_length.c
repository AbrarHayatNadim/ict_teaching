/* Count the characters of a string: stop at the null character '\0' */
#include <stdio.h>
#include <string.h>

int main()
{
    char name[80];
    int i = 0;
    printf("Enter a word: ");
    scanf("%79s", name);
    while (name[i] != '\0')
        i = i + 1;
    printf("%s has %d characters (loop).\n", name, i);
    printf("strlen says %d.\n", (int) strlen(name));
    return 0;
}
