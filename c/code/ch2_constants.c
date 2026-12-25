#include <stdio.h>

enum order { NEW, PAID, SENT, DONE };       /* 0, 1, 2, 3 */

int main(void)
{
    char one = 'A';
    char text[] = "A";
    enum order now = SENT;

    printf("%c is number %d\n", one, one);
    printf("\"A\" fills %d bytes\n", (int) sizeof text);
    printf("25 = %d = %d\n", 031, 0x19);    /* base 8, base 16 */
    printf("SENT is %d\n", now);
    return 0;
}
