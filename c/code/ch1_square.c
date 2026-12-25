#include <stdio.h>

int square(int n);              /* notice: this helper exists */

int main(void)
{
    int side = 4;
    int area = square(side);

    printf("Area: %d\n", area);
    printf("Area of 9: %d\n", square(9));
    return 0;
}

int square(int n)
{
    int answer = n * n;
    return answer;
}
