#include <stdio.h>

int shared;                     /* starts at 0 by itself */

int main(void)
{
    int local;                  /* starts with rubbish */
    int days[5] = {31, 28};     /* the rest becomes 0 */
    int prime[] = {2, 3, 5, 7}; /* C counts the boxes */
    char name[] = "Rina";       /* 4 letters + '\0' */

    local = 1;
    printf("%d %d\n", shared, local);
    printf("%d %d %d\n", days[0], days[1], days[2]);
    printf("%d primes\n", (int) (sizeof prime / sizeof prime[0]));
    printf("%s takes %d\n", name, (int) sizeof name);
    return 0;
}
