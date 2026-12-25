#include <stdio.h>

struct order {
    unsigned paid   : 1;            /* one bit each */
    unsigned packed : 1;
    unsigned sent   : 1;
    unsigned boxes  : 3;            /* 0 to 7 */
};

int main(void)
{
    struct order o = {1, 0, 0, 5};

    o.packed = 1;
    if (o.packed && !o.sent)
        printf("ready to send, %u boxes\n", o.boxes);
    printf("all in %d bytes\n", (int) sizeof o);
    return 0;
}
