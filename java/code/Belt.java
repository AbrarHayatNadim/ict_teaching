import java.util.*;
import java.util.stream.*;

public class Belt {
    public static void main(String[] args) {
        List<Integer> l = List.of(3, 8, 6);
        l.stream()
            .filter(n -> n > 5)             // sort out
            .map(n -> n * 2)                // change
            .forEach(n -> System.out.println(n));
        System.out.println(l);              // not changed

        Stream<Integer> s = l.stream().sorted();
        System.out.println(s.count());
        try {
            s.count();                      // used up already
        } catch (IllegalStateException e) {
            System.out.println("only once!");
        }
        System.out.println(l.stream().min(Integer::compare).get());
    }
}
