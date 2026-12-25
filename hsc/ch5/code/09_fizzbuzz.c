/* Divisible by 3: Fizz, by 5: Buzz, by both: FizzBuzz */
#include <stdio.h>

int main()
{
    int num;
    printf("Enter a number: ");
    scanf("%d", &num);
    if (num % 3 == 0 && num % 5 == 0)
        printf("FizzBuzz\n");
    else if (num % 3 == 0)
        printf("Fizz\n");
    else if (num % 5 == 0)
        printf("Buzz\n");
    else
        printf("%d\n", num);
    return 0;
}
