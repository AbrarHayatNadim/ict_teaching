#include <stdio.h>
#include <string.h>
#include <dirent.h>
#include <sys/stat.h>
#include <unistd.h>

int main(void)
{
    DIR *d;
    struct dirent *e;
    struct stat facts;
    FILE *f;

    mkdir("shop", 0755);                /* a folder with one file */
    f = fopen("shop/a.txt", "w");
    fputs("tea 3", f);
    fclose(f);

    d = opendir("shop");
    while ((e = readdir(d)) != NULL) {
        if (strcmp(e->d_name, ".") == 0 || strcmp(e->d_name, "..") == 0)
            continue;
        stat("shop/a.txt", &facts);
        printf("%s: %d bytes\n", e->d_name, (int) facts.st_size);
    }
    closedir(d);
    unlink("shop/a.txt");
    rmdir("shop");
    return 0;
}
