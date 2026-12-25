#include <stdio.h>

int main(void)
{
    int shelf[2][3] = {{0, 0, 0}, {0, 1, 0}};   /* 1 = the key */
    int r, s;

    for (r = 0; r < 2; r++)
        for (s = 0; s < 3; s++)
            if (shelf[r][s] == 1)
                goto found;         /* out of both loops */
    printf("no key\n");
    return 1;
found:
    printf("key in room %d, shelf %d\n", r, s);
    return 0;
}
