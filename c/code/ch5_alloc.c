#include <stdio.h>

#define SIZE 4
int land[SIZE];                 /* the plots */
int *next = land;               /* first free plot */

int *take(int n)                /* n plots, or NULL */
{
    if (land + SIZE - next >= n) {
        next += n;
        return next - n;
    }
    return NULL;
}

int main(void)
{
    int *rafi = take(2);
    int *mitu = take(1);
    int *late = take(5);

    rafi[1] = 7;
    *mitu = 8;
    printf("used: %d plots\n", (int) (next - land));
    printf("late one gets %s\n", late == NULL ? "nothing" : "land");
    return 0;
}
