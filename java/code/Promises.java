import java.util.*;

class Fruit implements Comparable<Fruit> {
    final String name;
    final int gram;

    Fruit(String name, int gram) {
        this.name = name;
        this.gram = gram;
    }

    public int compareTo(Fruit o) {
        return Integer.compare(gram, o.gram);
    }
}

class CountDown implements Iterable<Integer> {
    public Iterator<Integer> iterator() {
        return new Iterator<>() {
            int n = 3;
            public boolean hasNext() {
                return n > 0;
            }
            public Integer next() {
                return n--;
            }
        };
    }
}

public class Promises {
    public static void main(String[] args) {
        Fruit[] f = {new Fruit("mango", 300), new Fruit("lychee", 20)};
        Arrays.sort(f);
        System.out.println(f[0].name + " is the lightest");

        for (int n : new CountDown())
            System.out.print(n + " ");
        CharSequence text = new StringBuilder("go");
        System.out.println(text + " " + text.length());
    }
}
