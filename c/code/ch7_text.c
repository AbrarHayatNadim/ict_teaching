#include <stdio.h>
#include <string.h>
#include <ctype.h>

int main(void)
{
    char s[20] = "cha ";
    const char *password = "Tea4me";
    int i, digits = 0, capitals = 0;

    strcat(s, "chini");
    s[0] = toupper((unsigned char) s[0]);
    printf("%s, first i at %d\n", s, (int) (strchr(s, 'i') - s));

    for (i = 0; password[i]; i++) {
        if (isdigit((unsigned char) password[i]))
            digits++;
        if (isupper((unsigned char) password[i]))
            capitals++;
    }
    printf("password %s\n", digits && capitals ? "ok" : "too weak");
    return 0;
}
