/* Celsius to Fahrenheit: F = 1.8 * C + 32 */
#include <stdio.h>

int main()
{
    double C, F;
    printf("Temperature in Celsius: ");
    scanf("%lf", &C);
    F = 1.8 * C + 32;
    printf("Fahrenheit = %.1lf\n", F);
    return 0;
}
