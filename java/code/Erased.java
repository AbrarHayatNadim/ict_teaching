import java.util.*;

public class Erased {
    static class Row<T> {
        private final Object[] box = new Object[3];     // no new T[3]
        private int n = 0;

        void add(T x) {
            box[n++] = x;
        }

        @SuppressWarnings("unchecked")
        T get(int i) {
            return (T) box[i];
        }
    }

    public static void main(String[] args) {
        List<String> a = new ArrayList<>();
        List<Integer> b = new ArrayList<>();
        System.out.println(a.getClass() == b.getClass());   // the same!

        Row<String> r = new Row<>();
        r.add("cha");
        r.add("chini");
        System.out.println(r.get(1).length());
    }
}
