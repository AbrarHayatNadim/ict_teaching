#include <stdio.h>

int main(void)
{
    double milk = 3.9;
    int jar = milk;             /* the .9 is thrown away */
    int runs = 7, balls = 2;
    double wrong, right;
    char digit = '8';

    printf("jar: %d\n", jar);
    wrong = runs / balls;       /* 7 / 2 is 3, then 3.0 */
    right = (double) runs / balls;
    printf("wrong %.1f, right %.1f\n", wrong, right);
    printf("'8' as a number: %d\n", digit - '0');
    return 0;
}
