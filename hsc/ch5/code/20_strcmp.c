/* Compare two words with strcmp */
#include <stdio.h>
#include <string.h>

int main()
{
    char s1[80], s2[80];
    int value;
    printf("Enter two words: ");
    scanf("%79s %79s", s1, s2);
    value = strcmp(s1, s2);
    if (value == 0)
        printf("%s and %s are equal.\n", s1, s2);
    else if (value > 0)
        printf("%s comes after %s.\n", s1, s2);
    else
        printf("%s comes before %s.\n", s1, s2);
    return 0;
}
