#include <unistd.h>

int main(void)
{
    char bucket[4];
    int n;

    while ((n = read(0, bucket, sizeof bucket)) > 0)
        if (write(1, bucket, n) != n)
            return 1;
    if (write(1, "\n", 1) != 1)
        return 1;
    return 0;
}
