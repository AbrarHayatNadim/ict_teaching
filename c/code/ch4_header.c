/* In a real project these are three files.
   Here they stand one below the other.      */

/* ---------- calc.h : the notice board ---------- */
#ifndef CALC_H                  /* read it only once */
#define CALC_H
int area(int width, int height);
#endif

/* ---------- area.c : does the work ------------- */
/* #include "calc.h" */
int area(int width, int height)
{
    return width * height;
}

/* ---------- main.c : asks for it --------------- */
#include <stdio.h>
/* #include "calc.h" */
int main(void)
{
    printf("area: %d\n", area(4, 5));
    return 0;
}

/* build:  gcc main.c area.c -o program */
