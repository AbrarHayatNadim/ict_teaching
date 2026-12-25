import java.io.*;

public class FileDemo {
    public static void main(String[] args) {
        FileInputStream in = null;
        try {
            FileOutputStream out = new FileOutputStream("tea.txt");
            out.write('c');
            out.write('h');
            out.write('a');
            out.close();

            in = new FileInputStream("tea.txt");
            int c;
            while ((c = in.read()) != -1)
                System.out.print((char) c);
            System.out.println();
        } catch (IOException e) {
            System.out.println("trouble: " + e);
        } finally {                         // the old, long way
            try {
                if (in != null)
                    in.close();
            } catch (IOException e) {
                System.out.println("could not close");
            }
        }
    }
}
