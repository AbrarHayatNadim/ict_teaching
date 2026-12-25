#include <stdio.h>

/* a tiny memory manager: each piece has a size and a "used" note */
struct piece { int start, size, used; };
struct piece list[4] = {{0, 8, 0}};
int pieces = 1;

int take(int n)                         /* place of n units, or -1 */
{
    int i;
    for (i = 0; i < pieces; i++)        /* first piece that fits */
        if (!list[i].used && list[i].size >= n) {
            if (list[i].size > n) {     /* cut off the rest */
                list[pieces].start = list[i].start + n;
                list[pieces].size = list[i].size - n;
                pieces++;
                list[i].size = n;
            }
            list[i].used = 1;
            return list[i].start;
        }
    return -1;
}

void give_back(int start)
{
    int i;
    for (i = 0; i < pieces; i++)
        if (list[i].start == start)
            list[i].used = 0;
}

int main(void)
{
    int a = take(3), b = take(2), c;

    give_back(a);
    c = take(3);                        /* gets the old place */
    printf("a %d, b %d, c %d\n", a, b, c);
    printf("too much: %d\n", take(9));
    return 0;
}
