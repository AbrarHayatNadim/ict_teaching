#include <stdio.h>
#include <fcntl.h>
#include <unistd.h>

int main(void)
{
    int a, b;

    printf("in %d, out %d, errors %d\n",
           STDIN_FILENO, STDOUT_FILENO, STDERR_FILENO);
    a = open("/dev/null", O_RDONLY);
    b = open("/dev/null", O_RDONLY);
    printf("they follow each other: %s\n",
           b == a + 1 ? "yes" : "no");
    close(a);
    close(b);
    return 0;
}
