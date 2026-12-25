#include <stdio.h>
#include <string.h>

int compare(const char *s, const char *t)
{
    for (; *s == *t; s++, t++)
        if (*s == '\0')
            return 0;           /* the same to the end */
    return *s - *t;
}

int main(void)
{
    char mine[] = "tea";        /* my own copy */
    const char *wall = "tea";   /* only points at text */

    printf("same letters: %d\n", compare(mine, wall) == 0);
    mine[0] = 's';
    printf("%s %s\n", mine, wall);
    printf("compare: %d\n", compare(mine, wall));
    printf("strlen: %d\n", (int) strlen(mine));
    return 0;
}
