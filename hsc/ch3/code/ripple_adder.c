/* ripple_adder.c: a 4-bit adder built from four full adders (HSC ICT Chapter 3) */
#include <stdio.h>

void full_adder(int x, int y, int cin, int *s, int *cout) {
    *s = x ^ y ^ cin;
    *cout = (x & y) | (y & cin) | (x & cin);
}

int main(void) {
    int a, b, carry = 0, s, sum = 0;
    printf("Enter A and B (0 to 15): ");
    if (scanf("%d %d", &a, &b) != 2 || a < 0 || a > 15 || b < 0 || b > 15) {
        printf("Out of range.\n");
        return 1;
    }
    for (int k = 0; k < 4; k++) {                 /* from LSB (k = 0) to MSB */
        int x = (a >> k) & 1, y = (b >> k) & 1, cin = carry;
        full_adder(x, y, cin, &s, &carry);
        printf("bit %d: %d + %d + carry %d -> sum %d, carry %d\n", k, x, y, cin, s, carry);
        sum |= s << k;
    }
    sum |= carry << 4;                            /* final carry is the 5th bit */
    printf("%d + %d = %d\n", a, b, sum);
    return 0;
}
