import java.util.*;

public class Lists {
    public static void main(String[] args) {
        List<String> a = new ArrayList<>();
        a.add("Asma");
        a.add("Joy");
        a.add(1, "Bilu");               // in between
        a.set(2, "Joya");               // exchange
        System.out.println(a + " " + a.get(1));
        System.out.println(a.indexOf("Joya"));

        LinkedList<String> b = new LinkedList<>(a);
        b.addFirst("Teacher");
        b.removeLast();
        System.out.println(b);

        String[] back = a.toArray(new String[0]);
        System.out.println(back.length);
    }
}
