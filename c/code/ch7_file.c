#include <stdio.h>

int main(void)
{
    FILE *f;
    int c, lines = 0;

    f = fopen("diary.txt", "w");        /* new file */
    if (f == NULL)
        return 1;
    fprintf(f, "Hi\n");
    fclose(f);

    f = fopen("diary.txt", "a");        /* add at the end */
    fprintf(f, "Bye\n");
    fclose(f);

    f = fopen("diary.txt", "r");        /* read it back */
    while ((c = getc(f)) != EOF) {
        putchar(c);
        if (c == '\n')
            lines++;
    }
    fclose(f);
    printf("%d lines\n", lines);
    return 0;
}
