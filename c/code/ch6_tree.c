#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct node {
    char word[8];
    struct node *left, *right;      /* two of the same kind */
};

struct node *add(struct node *p, const char *w)
{
    if (p == NULL) {                /* a free place: new leaf */
        p = malloc(sizeof *p);
        strcpy(p->word, w);
        p->left = p->right = NULL;
    } else if (strcmp(w, p->word) < 0)
        p->left = add(p->left, w);
    else
        p->right = add(p->right, w);
    return p;
}

void show(struct node *p)           /* left, me, right */
{
    if (p != NULL) {
        show(p->left);
        printf("%s ", p->word);
        show(p->right);
    }
}

int main(void)
{
    struct node *root = NULL;

    root = add(root, "mango");
    root = add(root, "fish");
    root = add(root, "rice");
    show(root);
    putchar('\n');
    return 0;
}
