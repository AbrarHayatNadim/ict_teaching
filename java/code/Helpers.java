import java.util.*;

public class Helpers {
    public static void main(String[] args) {
        List<Integer> l = new ArrayList<>(List.of(9, 2, 5, 2));
        Collections.sort(l);
        System.out.println(l + " " + Collections.binarySearch(l, 5));
        Collections.reverse(l);
        System.out.println(l + " " + Collections.max(l));
        System.out.println(Collections.frequency(l, 2));
        Collections.shuffle(l, new Random(1));
        System.out.println(l.size());

        List<Integer> fixed = Collections.unmodifiableList(l);
        try {
            fixed.add(1);
        } catch (UnsupportedOperationException e) {
            System.out.println("only for reading");
        }
    }
}
