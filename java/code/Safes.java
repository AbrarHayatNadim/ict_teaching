import java.util.*;

class Holder<T> {
    protected T inside;
    Holder(T x) {
        inside = x;
    }
    T get() {
        return inside;
    }
}

class Safe<T> extends Holder<T> {       // the type is passed on
    private final int code;
    Safe(T x, int code) {
        super(x);
        this.code = code;
    }
    T open(int c) {
        return c == code ? inside : null;
    }
}

public class Safes {
    @SuppressWarnings({"rawtypes", "unchecked"})
    static void oldStyle() {
        List l = new ArrayList();       // raw: no label
        l.add("fish");
        try {
            Integer n = (Integer) l.get(0);
            System.out.println(n);
        } catch (ClassCastException e) {
            System.out.println("too late: no Integer inside");
        }
    }

    public static void main(String[] args) {
        Safe<String> s = new Safe<>("gold", 42);
        System.out.println(s.open(7) + " " + s.open(42));
        Holder<String> h = s;           // a Safe<String> is a Holder<String>
        System.out.println(h.get());
        oldStyle();
    }
}
