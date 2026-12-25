#include <stdio.h>

struct student { char name[8]; int mark; };

int main(void)
{
    struct student list[] = {
        {"Asma", 78}, {"Bilu", 64}, {"Joy", 91}
    };
    int n = sizeof list / sizeof list[0];
    int i, best = 0;

    for (i = 1; i < n; i++)
        if (list[i].mark > list[best].mark)
            best = i;
    printf("%d students, best: %s with %d\n",
           n, list[best].name, list[best].mark);
    return 0;
}
