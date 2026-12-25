#include <stdio.h>

struct item { char kind; int price; };

int main(void)
{
    struct item shop[3] = {{'T', 10}, {'S', 15}, {'C', 40}};
    struct item *p;
    int total = 0;

    for (p = shop; p < shop + 3; p++)
        total += p->price;
    printf("total %d\n", total);
    printf("char %d + int %d, but struct %d\n", (int) sizeof(char),
           (int) sizeof(int), (int) sizeof(struct item));
    return 0;
}
