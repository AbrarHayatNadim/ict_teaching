import java.io.IOException;
import java.nio.file.*;
import java.util.List;

public class NewFiles {
    public static void main(String[] args) throws IOException {
        Path a = Path.of("a.txt"), b = Path.of("b.txt");
        Files.writeString(a, "tea\nrice\n");
        List<String> l = Files.readAllLines(a);
        System.out.println(l + " " + Files.size(a));

        Files.copy(a, b, StandardCopyOption.REPLACE_EXISTING);
        Files.writeString(b, "oil\n", StandardOpenOption.APPEND);
        System.out.println(Files.readString(b).replace('\n', ' '));

        Files.delete(a);
        System.out.println(Files.exists(a) + " " + Files.exists(b));
        try {
            Files.delete(a);
        } catch (NoSuchFileException e) {
            System.out.println("no such file: " + e.getMessage());
        }
        Files.delete(b);
    }
}
