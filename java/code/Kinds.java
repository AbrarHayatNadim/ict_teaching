import java.io.FileReader;
import java.io.IOException;

public class Kinds {
    public static void main(String[] args) {
        try {                                       // checked: must
            FileReader f = new FileReader("missing.txt");
            f.close();
        } catch (IOException e) {
            System.out.println("checked: " + e.getClass().getSimpleName());
        }

        String s = null;
        try {                                       // unchecked: may
            System.out.println(s.length());
        } catch (RuntimeException e) {
            System.out.println("unchecked: " + e.getClass().getSimpleName());
        }

        Throwable t = new OutOfMemoryError();
        System.out.println(t instanceof Exception);
    }
}
