import java.io.*;
import java.nio.charset.StandardCharsets;

public class Pipes {
    public static void main(String[] args) throws IOException {
        byte[] data = "মা".getBytes(StandardCharsets.UTF_8);

        InputStream bytes = new ByteArrayInputStream(data);
        int n = 0;
        while (bytes.read() != -1)          // -1: the pipe is empty
            n++;
        System.out.println(n + " bytes");

        Reader chars = new InputStreamReader(
            new ByteArrayInputStream(data), StandardCharsets.UTF_8);
        int letters = 0;
        while (chars.read() != -1)
            letters++;
        System.out.println(letters + " characters");
        System.err.println("errors have their own pipe");
    }
}
