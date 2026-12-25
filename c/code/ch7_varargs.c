#include <stdio.h>
#include <stdarg.h>

int add(int how_many, ...)
{
    va_list queue;
    int total = 0;

    va_start(queue, how_many);          /* open the queue */
    while (how_many-- > 0)
        total += va_arg(queue, int);    /* take the next int */
    va_end(queue);
    return total;
}

int main(void)
{
    printf("%d\n", add(3, 5, 7, 8));
    printf("%d\n", add(2, 100, 1));
    return 0;
}
