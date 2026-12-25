#include <stdio.h>

#define FARE 15                 /* change it here only */
#define SEATS 40

int main(void)
{
    int people = 3;

    printf("%d people pay %d taka\n", people, people * FARE);
    printf("A full bus earns %d taka\n", SEATS * FARE);
    return 0;
}
