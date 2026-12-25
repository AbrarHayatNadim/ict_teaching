import java.util.*;

public class Reduce {
    public static void main(String[] args) {
        List<Integer> l = List.of(2, 3, 4);
        int sum = l.stream().reduce(0, (a, b) -> a + b);
        int product = l.stream().reduce(1, (a, b) -> a * b);
        System.out.println(sum + " " + product);

        Optional<String> longest = List.of("tea", "biscuit", "rice").stream()
            .reduce((a, b) -> a.length() >= b.length() ? a : b);
        System.out.println(longest.get());

        int chars = List.of("tea", "rice").parallelStream()
            .reduce(0, (n, s) -> n + s.length(), Integer::sum);
        System.out.println(chars);
    }
}
