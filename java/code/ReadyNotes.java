import java.lang.annotation.*;

@Retention(RetentionPolicy.RUNTIME)
@Repeatable(Tags.class)
@interface Tag { String value(); }          // one value: short form

@Retention(RetentionPolicy.RUNTIME)
@interface Tags { Tag[] value(); }

@FunctionalInterface
interface Taste { String of(String dish); }

public class ReadyNotes {
    @Tag("sweet")
    @Tag("cold")                            // the same note twice
    public static void dessert() { }

    @Deprecated(since = "2", forRemoval = false)
    static void old() { }

    @Override
    public String toString() {
        return "notes";
    }

    public static void main(String[] args) throws Exception {
        for (Tag t : ReadyNotes.class.getMethod("dessert").getAnnotationsByType(Tag.class))
            System.out.println(t.value());
        Taste t = dish -> dish + " tastes good";
        System.out.println(t.of("firni"));
        System.out.println(new ReadyNotes());
    }
}
