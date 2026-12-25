#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    const char *name = "missing.txt";
    FILE *f;

    printf("opening %s\n", name);
    f = fopen(name, "r");
    if (f == NULL) {
        fprintf(stderr, "sorry, cannot open %s\n", name);
        exit(1);                /* 1 = it did not work */
    }
    fclose(f);
    return 0;
}
