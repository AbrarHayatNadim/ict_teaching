#include <stdio.h>

struct person {
    char name[8];
    int age;
    double height;
};

int main(void)
{
    struct person girl = {"Rina", 9, 1.3};
    struct person copy;

    girl.age = girl.age + 1;        /* a birthday */
    copy = girl;                    /* everything at once */
    printf("%s, %d, %.1f m\n", copy.name, copy.age, copy.height);
    return 0;
}
