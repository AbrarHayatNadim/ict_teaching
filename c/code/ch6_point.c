#include <stdio.h>

struct point { int x, y; };

struct point make(int x, int y)     /* gives one back */
{
    struct point p;
    p.x = x;
    p.y = y;
    return p;
}

void move(struct point *p, int dx)  /* changes the original */
{
    p->x += dx;                     /* same as (*p).x */
}

int main(void)
{
    struct point taxi = make(5, 2);

    move(&taxi, 3);
    printf("taxi at %d, %d\n", taxi.x, taxi.y);
    return 0;
}
