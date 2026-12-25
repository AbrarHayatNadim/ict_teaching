import java.util.*;

public class Languages {
    public static class Texts extends ListResourceBundle {
        protected Object[][] getContents() {
            return new Object[][] {{"greet", "Good morning"}, {"bye", "Goodbye"}};
        }
    }

    public static class Texts_bn extends ListResourceBundle {
        protected Object[][] getContents() {
            return new Object[][] {{"greet", "শুভ সকাল"}};
        }
    }

    static void show(Locale l) {
        ResourceBundle b = ResourceBundle.getBundle("Languages$Texts", l);
        System.out.println(b.getString("greet") + " / " + b.getString("bye"));
    }

    public static void main(String[] args) {
        show(Locale.ENGLISH);
        show(new Locale("bn"));         // no "bye": taken from the base
    }
}
