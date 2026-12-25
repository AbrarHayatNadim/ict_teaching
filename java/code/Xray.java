import java.lang.reflect.*;
import java.util.*;

public class Xray {
    public static class Cooker {
        public boolean hot = false;
        public Cooker() { }
        public String cook(String what) {
            hot = true;
            return what + " is ready";
        }
    }

    public static void main(String[] args) throws Exception {
        Class<?> c = Class.forName("Xray$Cooker");      // only a text
        for (Method m : c.getDeclaredMethods())
            System.out.println(m.getReturnType().getSimpleName() + " " + m.getName()
                + " " + Modifier.isPublic(m.getModifiers()));

        Object o = c.getConstructor().newInstance();
        Object answer = c.getMethod("cook", String.class).invoke(o, "rice");
        System.out.println(answer);
        System.out.println(c.getField("hot").get(o));
    }
}
