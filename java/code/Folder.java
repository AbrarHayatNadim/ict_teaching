import java.io.*;

public class Folder {
    public static void main(String[] args) throws IOException {
        File dir = new File("shop");
        System.out.println(dir.exists() + " " + dir.mkdir());

        File a = new File(dir, "a.txt");
        System.out.println(a.createNewFile() + " " + a.length());
        new File(dir, "b.jpg").createNewFile();

        System.out.println(dir.isDirectory() + " " + dir.list().length);
        for (String s : dir.list((d, name) -> name.endsWith(".jpg")))
            System.out.println(s);

        System.out.println(a.renameTo(new File(dir, "c.txt")));
        System.out.println(dir.delete());       // not empty!
        for (File f : dir.listFiles())
            f.delete();
        System.out.println(dir.delete());
    }
}
