#include <stdio.h>

void press(int key)
{
    switch (key) {
    case 1:
        printf("shop\n");
        break;
    case 2:
    case 3:                     /* 2 and 3 do the same */
        printf("doctor\n");
        break;
    default:
        printf("wrong key\n");
        break;
    }
}

int main(void)
{
    press(1);
    press(3);
    press(9);
    return 0;
}
