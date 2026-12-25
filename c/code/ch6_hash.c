#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct entry { const char *word; int price; struct entry *next; };
struct entry *drawer[3];            /* all start as NULL */

unsigned hash(const char *s)        /* word -> drawer number */
{
    unsigned h = 0;
    while (*s)
        h = h * 31 + *s++;
    return h % 3;
}

void put(const char *word, int price)
{
    struct entry *e = malloc(sizeof *e);
    unsigned d = hash(word);

    e->word = word;
    e->price = price;
    e->next = drawer[d];            /* hook on in front */
    drawer[d] = e;
}

int get(const char *word)
{
    struct entry *e;
    for (e = drawer[hash(word)]; e != NULL; e = e->next)
        if (strcmp(e->word, word) == 0)
            return e->price;
    return -1;
}

int main(void)
{
    put("oil", 180);
    put("salt", 40);
    printf("salt %d\n", get("salt"));
    printf("gold %d\n", get("gold"));
    return 0;
}
