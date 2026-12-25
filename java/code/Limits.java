class Pair<K, V> {                      // two gaps
    final K key;
    final V value;

    Pair(K key, V value) {
        this.key = key;
        this.value = value;
    }
}

class Average<T extends Number> {       // only numbers
    double of(T[] all) {
        double sum = 0;
        for (T x : all)
            sum += x.doubleValue();     // every Number can do this
        return sum / all.length;
    }
}

public class Limits {
    public static void main(String[] args) {
        Pair<String, Integer> p = new Pair<>("oil", 180);
        System.out.println(p.key + " " + p.value);

        Integer[] marks = {7, 8, 9};
        System.out.println(new Average<Integer>().of(marks));
        // new Average<String>()        error: no Number
    }
}
