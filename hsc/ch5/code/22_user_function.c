/* A user-defined function: prototype, call and definition */
#include <stdio.h>

float celsius_to_fahrenheit(float celsius);   /* prototype */

int main()
{
    float celsius, fahrenheit;
    printf("Celsius: ");
    scanf("%f", &celsius);
    fahrenheit = celsius_to_fahrenheit(celsius);
    printf("Fahrenheit = %.1f\n", fahrenheit);
    return 0;
}

float celsius_to_fahrenheit(float celsius)
{
    return (celsius * 9 / 5) + 32;
}
