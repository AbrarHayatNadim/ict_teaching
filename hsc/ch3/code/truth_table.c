/* truth_table.c: truth table of a full adder (HSC ICT Chapter 3) */
#include <stdio.h>

int main(void) {
    printf(" x y Cin | S Cout\n");
    printf("---------+-------\n");
    for (int r = 0; r < 8; r++) {
        int x = (r >> 2) & 1, y = (r >> 1) & 1, c = r & 1;
        int s = x ^ y ^ c;                        /* sum: odd number of 1s */
        int cout = (x & y) | (y & c) | (x & c);   /* carry: at least two 1s */
        printf(" %d %d  %d  | %d  %d\n", x, y, c, s, cout);
    }
    return 0;
}
