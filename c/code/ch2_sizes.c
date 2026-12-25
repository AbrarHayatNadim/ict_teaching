#include <stdio.h>
#include <limits.h>

int main(void)
{
    char letter = 'A';
    int bags = 250;
    long long views = 5000000000LL;
    double litres = 2.75;
    unsigned int people = 170;

    printf("char %d byte: %c\n", (int) sizeof letter, letter);
    printf("int %d bytes: %d\n", (int) sizeof bags, bags);
    printf("long long %d bytes: %lld\n", (int) sizeof views, views);
    printf("double %d bytes: %.2f\n", (int) sizeof litres, litres);
    printf("unsigned: %u\n", people);
    printf("biggest int here: %d\n", INT_MAX);
    return 0;
}
