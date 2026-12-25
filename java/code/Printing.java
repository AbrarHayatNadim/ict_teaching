import java.io.PrintWriter;

public class Printing {
    public static void main(String[] args) {
        System.out.printf("%-8s %5.2f%n", "tea", 12.5);
        System.out.printf("%-8s %5.2f%n", "samosa", 7.0);

        PrintWriter slow = new PrintWriter(System.out);
        slow.print("[from the buffer] ");
        System.out.println("this comes first");
        slow.flush();                       // now it goes out

        PrintWriter p = new PrintWriter(System.out, true);
        p.println("শুভ সকাল");               // true: flushes itself
    }
}
