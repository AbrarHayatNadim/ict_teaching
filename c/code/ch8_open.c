#include <stdio.h>
#include <fcntl.h>
#include <unistd.h>

int main(void)
{
    int fd, again;

    fd = creat("shop.txt", 0644);       /* rw-r--r-- */
    if (fd == -1) {
        perror("shop.txt");
        return 1;
    }
    if (write(fd, "open\n", 5) == 5)
        printf("5 bytes written\n");
    close(fd);

    unlink("shop.txt");                 /* take it away */
    again = open("shop.txt", O_RDONLY);
    printf("opening it again gives %d\n", again);
    return 0;
}
