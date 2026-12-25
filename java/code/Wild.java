import java.util.*;

public class Wild {
    static int size(List<?> any) {              // only looks
        return any.size();
    }

    static double sum(List<? extends Number> l) {   // reads numbers
        double s = 0;
        for (Number x : l)
            s += x.doubleValue();
        return s;
    }

    static void fill(List<? super Integer> l) {     // puts Integers in
        l.add(5);
    }

    public static void main(String[] args) {
        List<Integer> whole = new ArrayList<>(List.of(1, 2));
        List<Double> parts = List.of(0.5, 0.25);
        System.out.println(size(whole) + " " + size(parts));
        System.out.println(sum(whole) + " " + sum(parts));

        List<Number> mixed = new ArrayList<>();
        fill(mixed);
        fill(whole);
        System.out.println(mixed + " " + whole);
    }
}
