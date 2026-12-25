#include <stdio.h>

int mayor = 100;                /* known from here on */

void rafi_home(void)
{
    int khoka = 7;              /* known only here */
    printf("khoka %d, mayor %d\n", khoka, mayor);
}

void mitu_home(void)
{
    int khoka = 9;              /* another khoka */
    mayor++;
    printf("khoka %d, mayor %d\n", khoka, mayor);
}

int main(void)
{
    rafi_home();
    mitu_home();
    rafi_home();
    return 0;
}
