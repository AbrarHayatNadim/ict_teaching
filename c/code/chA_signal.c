#include <stdio.h>
#include <signal.h>

volatile sig_atomic_t asked_to_stop = 0;

void on_ctrl_c(int number)
{
    (void) number;
    asked_to_stop = 1;              /* only a note */
}

int main(void)
{
    int dish;

    signal(SIGINT, on_ctrl_c);      /* who answers Ctrl+C */
    for (dish = 1; dish <= 5 && !asked_to_stop; dish++) {
        if (dish == 3)
            raise(SIGINT);          /* as if you pressed Ctrl+C */
        printf("dish %d finished\n", dish);
    }
    printf("stopping tidily\n");
    return 0;
}
