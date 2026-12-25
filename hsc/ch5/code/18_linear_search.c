/* Linear search: look at each element until the key is found */
#include <stdio.h>

int main()
{
    int ara[] = {1, 2, 3, 5, 8, 13, 21, 34, 55};
    int key, i, n = 9;
    printf("Number to find: ");
    scanf("%d", &key);
    for (i = 0; i < n; i++) {
        if (ara[i] == key) {
            printf("%d is found at index %d.\n", key, i);
            break;
        }
    }
    if (i == n)
        printf("%d is not in the array.\n", key);
    return 0;
}
