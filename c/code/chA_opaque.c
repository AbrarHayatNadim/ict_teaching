#include <stdio.h>
#include <stdlib.h>

/* what the user sees, in box.h */
struct box;                         /* no details */
struct box *box_new(int money);
int box_look(struct box *b);

int main(void)
{
    struct box *b = box_new(50);

    printf("inside: %d\n", box_look(b));
    free(b);
    return 0;
}

/* what only the library knows, in box.c */
struct box { int money; };

struct box *box_new(int money)
{
    struct box *b = malloc(sizeof *b);
    b->money = money;
    return b;
}

int box_look(struct box *b)
{
    return b->money;
}
