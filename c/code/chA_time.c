#include <stdio.h>
#include <time.h>

int main(void)
{
    struct tm day = {0};
    char text[40];

    day.tm_mday = 16;
    day.tm_mon = 11;            /* 11 = December */
    day.tm_year = 71;           /* 1900 + 71 */
    day.tm_hour = 12;
    day.tm_isdst = -1;
    mktime(&day);               /* finds the day of the week */
    strftime(text, sizeof text, "%A, %d %B %Y", &day);
    printf("%s\n", text);
    printf("day %d of the year\n", day.tm_yday + 1);
    return 0;
}
