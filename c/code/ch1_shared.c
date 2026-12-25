#include <stdio.h>

int board = 0;                  /* outside: shared by all */

void rafi(void)
{
    int diary = 5;              /* inside: only rafi's */
    board = board + diary;
}

void mitu(void)
{
    board = board + 3;          /* she cannot see diary */
}

int main(void)
{
    rafi();
    mitu();
    printf("The board says %d\n", board);
    return 0;
}
