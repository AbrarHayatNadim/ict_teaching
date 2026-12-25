import java.io.IOException;
import java.nio.file.*;
import java.nio.file.attribute.BasicFileAttributes;
import java.util.stream.Stream;

public class Walk {
    public static void main(String[] args) throws IOException {
        Path home = Path.of("home");
        Files.createDirectories(home.resolve("photos"));
        Files.writeString(home.resolve("photos/cat.jpg"), "meow");
        Files.writeString(home.resolve("note.txt"), "hi");

        try (Stream<Path> all = Files.walk(home)) {
            all.sorted().forEach(System.out::println);
        }
        try (DirectoryStream<Path> d = Files.newDirectoryStream(home, "*.txt")) {
            for (Path p : d)
                System.out.println("text: " + p.getFileName());
        }
        BasicFileAttributes at = Files.readAttributes(
            home.resolve("photos/cat.jpg"), BasicFileAttributes.class);
        System.out.println(at.size() + " " + at.isDirectory());
        System.out.println(Path.of("home/x/../note.txt").normalize());
    }
}
