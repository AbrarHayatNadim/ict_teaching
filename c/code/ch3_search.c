#include <stdio.h>

/* find a roll number in a sorted list by halving */
int find(int x, int list[], int n)
{
    int low = 0, high = n - 1, mid;

    while (low <= high) {
        mid = (low + high) / 2;
        if (x < list[mid])
            high = mid - 1;     /* look left */
        else if (x > list[mid])
            low = mid + 1;      /* look right */
        else
            return mid;         /* found */
    }
    return -1;
}

int main(void)
{
    int roll[] = {3, 8, 12, 19, 27, 31, 40};

    printf("27 is in box %d\n", find(27, roll, 7));
    printf("9 is in box %d\n", find(9, roll, 7));
    return 0;
}
