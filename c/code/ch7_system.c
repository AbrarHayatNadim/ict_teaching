#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    int result;

    printf("asking the system...\n");
    fflush(stdout);
    result = system("echo hello from another program");
    printf("it said %d\n", result);
    return 0;
}
