public class Biggest {
    static <T extends Comparable<T>> T biggest(T[] all) {
        T best = all[0];
        for (T x : all)
            if (x.compareTo(best) > 0)
                best = x;
        return best;
    }

    interface Holder<T> {               // a generic interface
        T get();
    }

    static class Text implements Holder<String> {
        public String get() {
            return "held";
        }
    }

    public static void main(String[] args) {
        Integer[] ages = {7, 9, 8};
        String[] names = {"Asma", "Rina", "Joy"};
        System.out.println(biggest(ages));
        System.out.println(biggest(names));
        System.out.println(new Text().get());
    }
}
