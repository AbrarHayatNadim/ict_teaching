import java.util.*;

public class Sets {
    public static void main(String[] args) {
        Set<Integer> s = new HashSet<>();
        System.out.println(s.add(5) + " " + s.add(2) + " " + s.add(5));
        System.out.println(s.size());

        Set<String> order = new LinkedHashSet<>(List.of("tea", "bread", "egg"));
        order.add("tea");
        System.out.println(order);

        TreeSet<Integer> t = new TreeSet<>(List.of(50, 10, 30));
        System.out.println(t + " " + t.first());
        System.out.println(t.higher(10) + " " + t.floor(45));
        System.out.println(t.headSet(30) + " " + t.descendingSet());
    }
}
