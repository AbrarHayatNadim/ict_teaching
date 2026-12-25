#include <stdio.h>

int main(void)
{
    const char *item[] = {"tea", "samosa"};
    int count[] = {3, 12}, i;
    double price[] = {10, 7.5};
    char line[20];

    for (i = 0; i < 2; i++)     /* - puts the text on the left */
        printf("%-8s|%4d|%8.2f\n", item[i], count[i],
               count[i] * price[i]);
    printf("time %02d:%02d, 100%%\n", 9, 5);
    sprintf(line, "table %d", 4);       /* into a string */
    printf("%s\n", line);
    return 0;
}
