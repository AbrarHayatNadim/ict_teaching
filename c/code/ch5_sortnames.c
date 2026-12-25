#include <stdio.h>
#include <string.h>

int main(void)
{
    const char *name[] = {"Rina", "Asma", "Kamal"};
    const char *spare;
    int i, j;

    for (i = 0; i < 2; i++)
        for (j = i + 1; j < 3; j++)
            if (strcmp(name[i], name[j]) > 0) {
                spare = name[i];        /* only slips move */
                name[i] = name[j];
                name[j] = spare;
            }
    for (i = 0; i < 3; i++)
        printf("%s\n", name[i]);
    return 0;
}
