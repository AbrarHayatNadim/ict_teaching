import java.util.*;

public class OldDates {
    public static void main(String[] args) {
        Date start = new Date(0);               // 1 January 1970, GMT
        System.out.println(start.before(new Date()));

        Calendar c = new GregorianCalendar(1971, Calendar.DECEMBER, 16);
        System.out.println(c.get(Calendar.MONTH));      // from 0
        System.out.println(c.get(Calendar.DAY_OF_WEEK) == Calendar.THURSDAY);
        c.add(Calendar.DAY_OF_MONTH, 16);
        System.out.println(c.get(Calendar.YEAR));

        TimeZone dhaka = TimeZone.getTimeZone("Asia/Dhaka");
        System.out.println(dhaka.getRawOffset() / 3_600_000 + " hours");
        System.out.println(String.format(Locale.GERMANY, "%,.1f", 1234.5));
        System.out.println(Currency.getInstance("BDT").getDefaultFractionDigits());
        System.out.println(new Locale("bn", "BD").getCountry());
    }
}
