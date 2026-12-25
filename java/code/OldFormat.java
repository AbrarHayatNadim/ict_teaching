import java.text.*;
import java.util.*;

public class OldFormat {
    public static void main(String[] args) throws ParseException {
        SimpleDateFormat f = new SimpleDateFormat("dd.MM.yyyy", Locale.ENGLISH);
        Date d = f.parse("16.12.1971");
        System.out.println(f.format(d));
        System.out.println(new SimpleDateFormat("EEEE, d MMMM", Locale.ENGLISH).format(d));

        f.setLenient(false);                    // be strict
        try {
            f.parse("32.12.1971");
        } catch (ParseException e) {
            System.out.println("no such day");
        }
        System.out.println(NumberFormat.getInstance(Locale.US).format(1234567.891));
        System.out.println(NumberFormat.getPercentInstance(Locale.US).format(0.25));
    }
}
