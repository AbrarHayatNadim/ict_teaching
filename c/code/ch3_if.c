#include <stdio.h>

int main(void)
{
    int balance = 500, amount;

    for (amount = 300; amount <= 600; amount += 300) {
        if (amount > balance)
            printf("%d: not enough money\n", amount);
        else {
            balance -= amount;
            printf("%d paid, %d left\n", amount, balance);
        }
    }
    return 0;
}
