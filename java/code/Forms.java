import java.util.*;

public class Forms {
    public static void main(String[] args) {
        System.out.println(String.format("INV-%05d", 42));
        System.out.printf("|%-8s|%8s|%n", "left", "right");
        System.out.printf("%,d taka, %.1f%%%n", 1234567, 12.55);
        System.out.printf("%+d %x %c %b%n", 7, 255, 'A', true);
        System.out.printf("%2$s before %1$s%n", "one", "two");

        Calendar c = new GregorianCalendar(1971, Calendar.DECEMBER, 16);
        System.out.printf("%td %<tB %<tY%n", c);    // < : the same again

        try (Formatter f = new Formatter()) {
            f.format("%s-%s", "a", "b");
            System.out.println(f);
        }
    }
}
