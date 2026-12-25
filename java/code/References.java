import java.util.*;
import java.util.function.*;

public class References {
    static boolean even(int n) {
        return n % 2 == 0;
    }

    public static void main(String[] args) {
        Function<String, Integer> length = String::length;
        System.out.println(length.apply("Rina"));

        IntPredicate p = References::even;      // a static method
        System.out.println(p.test(7));

        Supplier<List<String>> maker = ArrayList::new;  // a constructor
        List<String> l = maker.get();
        l.add("oil");
        l.add("rice");
        l.forEach(System.out::println);         // a method of an object
    }
}
