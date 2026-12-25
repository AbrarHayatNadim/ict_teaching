import java.time.*;
import java.time.format.*;
import java.time.temporal.ChronoUnit;
import java.util.Locale;

public class NewTime {
    public static void main(String[] args) {
        LocalDate victory = LocalDate.of(1971, 12, 16);     // months from 1!
        System.out.println(victory.getDayOfWeek() + " " + victory.isLeapYear());
        System.out.println(victory.plusDays(16));

        LocalDate eid = LocalDate.parse("2026-03-21");
        System.out.println(Period.between(victory, eid).getYears() + " years");
        System.out.println(ChronoUnit.DAYS.between(victory, eid) + " days");

        LocalTime t = LocalTime.of(22, 30).plus(Duration.ofHours(3));
        System.out.println(t);
        ZonedDateTime dhaka = LocalDateTime.of(eid, LocalTime.NOON)
            .atZone(ZoneId.of("Asia/Dhaka"));
        System.out.println(dhaka.withZoneSameInstant(ZoneId.of("Asia/Tokyo")).toLocalTime());
        System.out.println(eid.format(DateTimeFormatter.ofPattern("d MMMM yyyy", Locale.ENGLISH)));
    }
}
