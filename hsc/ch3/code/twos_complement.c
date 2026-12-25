/* twos_complement.c: 8-bit 2's complement and subtraction by addition (HSC ICT Chapter 3) */
#include <stdio.h>

void print8(unsigned char v) {
    for (int i = 7; i >= 0; i--) putchar((v >> i) & 1 ? '1' : '0');
}

int main(void) {
    int a, b;
    printf("Enter A and B (-128 to 127): ");
    if (scanf("%d %d", &a, &b) != 2 || a < -128 || a > 127 || b < -128 || b > 127) {
        printf("Out of range.\n");
        return 1;
    }
    unsigned char A = (unsigned char)a, B = (unsigned char)b;
    unsigned char ones = (unsigned char)~B;            /* 1's complement: invert every bit */
    unsigned char negB = (unsigned char)(ones + 1);    /* 2's complement: add 1 */
    unsigned int sum = (unsigned int)A + negB;          /* plain binary addition */
    unsigned char R = (unsigned char)sum;               /* keep 8 bits, drop the carry */

    printf("A          = "); print8(A); printf("  (%d)\n", a);
    printf("B          = "); print8(B); printf("  (%d)\n", b);
    printf("1's comp B = "); print8(ones); printf("\n");
    printf("2's comp B = "); print8(negB); printf("  (-B)\n");
    printf("A + (-B)   = "); print8(R);
    printf("  carry out %u (ignored)\n", sum >> 8);
    printf("Result     = %d\n", (signed char)R);
    if (a - b < -128 || a - b > 127) printf("Overflow: %d does not fit in 8 bits.\n", a - b);
    return 0;
}
