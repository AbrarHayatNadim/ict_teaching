/* Library functions from math.h: sqrt and pow (compile with -lm) */
#include <stdio.h>
#include <math.h>

int main()
{
    double num, x, y;
    printf("Number for square root: ");
    scanf("%lf", &num);
    printf("Square root of %.2lf is %.2lf\n", num, sqrt(num));
    printf("x and y for x to the power y: ");
    scanf("%lf %lf", &x, &y);
    printf("%.0lf to the power %.0lf is %.0lf\n", x, y, pow(x, y));
    return 0;
}
