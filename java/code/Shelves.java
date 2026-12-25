import java.util.*;

public class Shelves {
    static void fill(Collection<String> c) {    // any collection will do
        c.add("oil");
        c.add("rice");
        c.add("oil");
        System.out.println(c.size() + " " + c.contains("rice"));
    }

    public static void main(String[] args) {
        Collection<String> list = new ArrayList<>();
        Collection<String> set = new HashSet<>();
        fill(list);
        fill(set);                              // no doubles
        list.addAll(set);
        list.remove("oil");                     // only the first one
        System.out.println(list.size());
        System.out.println(List.of("a", "b"));  // fixed, can't change
        list.clear();
        System.out.println(list.isEmpty());
    }
}
