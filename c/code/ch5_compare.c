#include <stdio.h>
#include <string.h>

int main(void)
{
    char box[3][10] = {"tea", "sugar", "biscuit"};
    const char *slip[3] = {"tea", "sugar", "biscuit"};
    int i, letters = 0;

    for (i = 0; i < 3; i++)
        letters += strlen(slip[i]) + 1;
    printf("table: %d bytes\n", (int) sizeof box);
    printf("texts: %d bytes\n", letters);
    printf("3 pointers: %d bytes\n", (int) sizeof slip);
    box[0][0] = 's';            /* allowed: my own copy */
    printf("%s, %s\n", box[0], slip[0]);
    return 0;
}
