import java.io.*;
import java.util.*;

public class OldTimers {
    public static void main(String[] args) throws IOException {
        Vector<String> v = new Vector<>(List.of("old", "gold"));
        Enumeration<String> e = v.elements();
        while (e.hasMoreElements())
            System.out.println(e.nextElement());

        Properties p = new Properties();
        p.setProperty("port", "8080");
        StringWriter file = new StringWriter();     // instead of a file
        p.store(file, null);
        System.out.println(file.toString().contains("port=8080"));

        Properties q = new Properties();
        q.load(new StringReader("port=9090\nname=shop"));
        System.out.println(q.getProperty("port"));
        System.out.println(q.getProperty("color", "blue"));
    }
}
