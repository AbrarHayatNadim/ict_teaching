/* base_convert.c: decimal to any base from 2 to 16, showing the working */
#include <stdio.h>

int main(void) {
    const char digits[] = "0123456789ABCDEF";
    int n, base, i = 0;
    char out[64];
    printf("Decimal number: ");  scanf("%d", &n);
    printf("Target base (2-16): "); scanf("%d", &base);
    if (n == 0) { printf("Answer: 0\n"); return 0; }
    while (n > 0) {
        printf("%6d / %d = %5d  remainder %c\n", n, base, n / base, digits[n % base]);
        out[i++] = digits[n % base];      /* remainder is the next digit */
        n /= base;
    }
    printf("Answer (read bottom to top): ");
    while (i > 0) putchar(out[--i]);
    putchar('\n');
    return 0;
}
