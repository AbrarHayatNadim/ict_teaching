#include <stdio.h>
#include <setjmp.h>

jmp_buf mark;

void read_line(int n)
{
    if (n == 3)
        longjmp(mark, 7);       /* trouble: straight back */
    printf("line %d ok\n", n);
}

void read_page(void)
{
    int n;
    for (n = 1; n <= 5; n++)
        read_line(n);
}

int main(void)
{
    if (setjmp(mark) == 0)      /* 0 at first, 7 after the jump */
        read_page();
    else
        printf("trouble, back at the mark\n");
    return 0;
}
