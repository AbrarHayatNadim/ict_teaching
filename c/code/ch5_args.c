#include <stdio.h>

/* greet Rina -n Karim      -n : number the lines */
int main(int argc, char *argv[])
{
    int i, numbers = 0, line = 0;

    for (i = 1; i < argc; i++)
        if (argv[i][0] == '-' && argv[i][1] == 'n')
            numbers = 1;
    for (i = 1; i < argc; i++) {
        if (argv[i][0] == '-')
            continue;
        if (numbers)
            printf("%d. ", ++line);
        printf("Hello, %s\n", argv[i]);
    }
    return 0;
}
