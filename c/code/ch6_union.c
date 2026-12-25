#include <stdio.h>

enum kind { NUMBER, TEXT };

struct cell {
    enum kind kind;                 /* the note on the lid */
    union { int number; char text[4]; } v;
};

void show(struct cell c)
{
    if (c.kind == NUMBER)
        printf("number %d\n", c.v.number);
    else
        printf("text %s\n", c.v.text);
}

int main(void)
{
    struct cell c;

    c.kind = NUMBER;
    c.v.number = 25;
    show(c);
    c.kind = TEXT;
    c.v.text[0] = 'o'; c.v.text[1] = 'k'; c.v.text[2] = '\0';
    show(c);
    printf("the union takes %d bytes\n", (int) sizeof c.v);
    return 0;
}
