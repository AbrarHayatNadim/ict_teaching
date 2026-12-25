import java.util.*;
import java.util.stream.*;

public class Endless {
    public static void main(String[] args) {
        List<Integer> l = Stream.iterate(1, n -> n * 2)
            .limit(5).collect(Collectors.toList());
        System.out.println(l);

        Iterator<Integer> it = l.stream().skip(2).iterator();
        while (it.hasNext())                    // by hand
            System.out.print(it.next() + " ");
        System.out.println();

        int first = Stream.iterate(1, n -> n + 1)
            .filter(n -> n * n > 50).findFirst().get();
        System.out.println(first);
        System.out.println(l.stream().allMatch(n -> n > 0)
            + " " + l.stream().anyMatch(n -> n > 100));
    }
}
