import java.util.*;
import java.util.stream.*;

public class Packing {
    public static void main(String[] args) {
        List<String> all = List.of("mango", "milk", "tea", "toast", "tea");

        List<String> shortOnes = all.stream()
            .filter(s -> s.length() < 5).collect(Collectors.toList());
        Set<String> once = all.stream()
            .collect(Collectors.toCollection(TreeSet::new));
        System.out.println(shortOnes + " " + once);

        Map<Character, List<String>> drawers = all.stream()
            .collect(Collectors.groupingBy(s -> s.charAt(0)));
        System.out.println(drawers);
        Map<Character, Long> count = all.stream()
            .collect(Collectors.groupingBy(s -> s.charAt(0), Collectors.counting()));
        System.out.println(count);

        System.out.println(all.stream().distinct()
            .collect(Collectors.joining(", ", "[", "]")));
    }
}
