import java.util.*;

public class Walking {
    public static void main(String[] args) {
        List<Integer> l = new ArrayList<>(List.of(4, 7, 8, 9));
        Iterator<Integer> it = l.iterator();
        while (it.hasNext()) {
            int n = it.next();
            if (n % 2 == 1)
                it.remove();            // allowed while walking
        }
        System.out.println(l);

        ListIterator<Integer> li = l.listIterator();
        while (li.hasNext())
            li.set(li.next() * 10);     // exchange while walking
        while (li.hasPrevious())        // and back again
            System.out.print(li.previous() + " ");
        System.out.println();

        Spliterator<Integer> s = l.spliterator();
        s.tryAdvance(n -> System.out.println("first " + n));
        s.forEachRemaining(n -> System.out.println("rest " + n));
    }
}
