#include <stdio.h>

int main(void)
{
    int age = 12, ticket = 1, parent = 0;
    int ok;

    ok = age >= 10;
    printf("age ok: %d\n", ok);
    ok = ticket && parent;
    printf("ticket and parent: %d\n", ok);
    ok = ticket || parent;
    printf("ticket or parent: %d\n", ok);
    ok = !ticket;
    printf("no ticket: %d\n", ok);
    return 0;
}
