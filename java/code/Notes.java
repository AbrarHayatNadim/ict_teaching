import java.lang.annotation.Retention;
import java.lang.annotation.RetentionPolicy;

@Retention(RetentionPolicy.RUNTIME)         // keep it while running
@interface Lesson {
    String topic();
    int minutes() default 10;               // a value if none is given
}

public class Notes {
    @Lesson(topic = "tea", minutes = 5)
    public void a() { }

    @Lesson(topic = "biryani")
    public void b() { }

    public static void main(String[] args) throws Exception {
        for (String name : new String[] {"a", "b"}) {
            Lesson n = Notes.class.getMethod(name).getAnnotation(Lesson.class);
            System.out.println(n.topic() + ": " + n.minutes() + " min");
        }
    }
}
