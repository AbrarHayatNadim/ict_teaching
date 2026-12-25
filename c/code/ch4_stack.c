#include <stdio.h>

int pile[10];                   /* shared by push and pop */
int top = 0;

void push(int n)
{
    if (top < 10)
        pile[top++] = n;
}

int pop(void)
{
    return top > 0 ? pile[--top] : 0;
}

int main(void)
{
    int second;

    push(3);                    /* 3 4 + */
    push(4);
    push(pop() + pop());
    push(10);                   /* 10 - : ten less */
    second = pop();
    push(pop() - second);
    printf("answer: %d\n", pop());
    return 0;
}
