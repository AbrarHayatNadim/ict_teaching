import java.util.*;
import java.util.function.IntPredicate;

public class Sieve {
    static List<Integer> keep(int[] all, IntPredicate rule) {
        List<Integer> kept = new ArrayList<>();
        for (int n : all)
            if (rule.test(n))
                kept.add(n);
        return kept;
    }

    public static void main(String[] args) {
        int[] all = {3, 8, 12};
        System.out.println(keep(all, n -> n > 5));

        int limit = 10;                 // read, never changed
        System.out.println(keep(all, n -> n < limit));
        // limit++;                     then the lambda is an error
    }
}
