#include <stdio.h>
#include <fcntl.h>
#include <unistd.h>

int main(void)
{
    char c = '?';
    long size;
    int fd = open("word.txt", O_RDWR | O_CREAT | O_TRUNC, 0644);

    if (fd == -1 || write(fd, "chini", 5) != 5)
        return 1;
    lseek(fd, 3, SEEK_SET);             /* 3 from the start */
    if (read(fd, &c, 1) == 1)
        printf("letter: %c\n", c);
    size = lseek(fd, 0, SEEK_END);      /* go to the end */
    printf("size: %ld bytes\n", size);
    close(fd);
    unlink("word.txt");
    return 0;
}
