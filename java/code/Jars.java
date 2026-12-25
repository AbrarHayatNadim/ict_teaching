class Jar<T> {                          // T: filled in later
    private T inside;

    void put(T x) {
        inside = x;
    }

    T take() {
        return inside;
    }
}

public class Jars {
    public static void main(String[] args) {
        Jar<String> a = new Jar<>();
        a.put("rice");
        String s = a.take();            // no cast needed
        System.out.println(s.toUpperCase());

        Jar<Integer> b = new Jar<>();
        b.put(60);
        int n = b.take();
        System.out.println(n + 1);
        // b.put("fish");               error: not an Integer
    }
}
