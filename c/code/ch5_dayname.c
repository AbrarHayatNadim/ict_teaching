#include <stdio.h>

const char *day_name(int n)
{
    static const char *name[] = {
        "none", "Sat", "Sun", "Mon", "Tue"
    };

    return (n < 1 || n > 4) ? name[0] : name[n];
}

int main(void)
{
    printf("%s\n", day_name(2));
    printf("%s\n", day_name(9));
    return 0;
}
