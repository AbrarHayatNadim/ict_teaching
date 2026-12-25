import java.io.*;

public class ByteStreams {
    static int count(InputStream in) throws IOException {   // any source
        int n = 0;
        while (in.read() != -1)
            n++;
        return n;
    }

    public static void main(String[] args) throws IOException {
        byte[] data = {65, 66, 67};
        try (FileOutputStream out = new FileOutputStream("abc.bin")) {
            out.write(data);
        }
        try (FileInputStream f = new FileInputStream("abc.bin")) {
            System.out.println("file: " + count(f));
        }
        InputStream two = new SequenceInputStream(
            new ByteArrayInputStream(data), new ByteArrayInputStream(data));
        System.out.println("both: " + count(two));

        ByteArrayOutputStream mem = new ByteArrayOutputStream();
        mem.write(data, 1, 2);
        System.out.println(mem.toString());
        new File("abc.bin").delete();
    }
}
