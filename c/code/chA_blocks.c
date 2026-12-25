#include <stdio.h>

int main(void)
{
    int prices[3] = {10, 20, 35}, last = 0;
    FILE *f = fopen("prices.bin", "wb");

    if (f == NULL)
        return 1;
    fwrite(prices, sizeof prices[0], 3, f);     /* one go */
    printf("%ld bytes\n", ftell(f));
    fclose(f);

    f = fopen("prices.bin", "rb");
    fseek(f, 2 * sizeof(int), SEEK_SET);        /* to the third */
    if (fread(&last, sizeof last, 1, f) == 1)
        printf("last price %d\n", last);
    fclose(f);
    printf("removed: %s\n", remove("prices.bin") == 0 ? "yes" : "no");
    return 0;
}
