/* A job needs age between 18 and 35: logical AND (&&) */
#include <stdio.h>

int main()
{
    int age;
    printf("Enter your age: ");
    scanf("%d", &age);
    if (age >= 18 && age <= 35)
        printf("Yes, you are eligible.\n");
    else
        printf("Sorry, you are not eligible.\n");
    return 0;
}
