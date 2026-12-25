/* Arithmetic with int variables (note: int / int drops the fraction) */
#include <stdio.h>

int main()
{
    int number1 = 12, number2 = 5;
    printf("number1 + number2 = %d\n", number1 + number2);
    printf("number1 - number2 = %d\n", number1 - number2);
    printf("number1 * number2 = %d\n", number1 * number2);
    printf("number1 / number2 = %d\n", number1 / number2);
    printf("number1 %% number2 = %d\n", number1 % number2);
    printf("12.0 / 5 = %f\n", 12.0 / 5);
    return 0;
}
