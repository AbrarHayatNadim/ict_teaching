import java.io.*;
import java.nio.charset.StandardCharsets;

public class TextFiles {
    public static void main(String[] args) throws IOException {
        File f = new File("letter.txt");
        try (PrintWriter out = new PrintWriter(
                new FileWriter(f, StandardCharsets.UTF_8))) {
            out.println("প্রিয় দাদি");
            out.println("Dear Grandma");
        }
        try (BufferedReader in = new BufferedReader(
                new FileReader(f, StandardCharsets.UTF_8))) {
            String line;
            while ((line = in.readLine()) != null)
                System.out.println(line.length() + ": " + line);
        }
        f.delete();

        PushbackReader p = new PushbackReader(new StringReader("==5"));
        int c = p.read();
        p.unread(c);                        // put it back
        System.out.println((char) p.read());
    }
}
