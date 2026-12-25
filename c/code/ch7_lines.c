#include <stdio.h>
#include <string.h>

int main(void)
{
    char line[8];               /* 7 letters + '\0' */
    int n = 0;

    while (fgets(line, sizeof line, stdin) != NULL) {
        n++;
        line[strcspn(line, "\n")] = '\0';   /* cut the \n */
        printf("%d: %s\n", n, line);
    }
    return 0;
}
