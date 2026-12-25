import java.util.function.*;

public class Slots {
    public static void main(String[] args) {
        Supplier<String> tree = () -> "mango";
        Predicate<String> ripe = m -> m.length() > 3;
        Function<String, Integer> weigh = m -> m.length() * 50;
        Consumer<Integer> tell = g -> System.out.println(g + " g");
        BinaryOperator<Integer> add = (a, b) -> a + b;

        String m = tree.get();
        if (ripe.test(m)) {
            int g = weigh.apply(m);
            tell.accept(g);
            tell.accept(add.apply(g, 100));
        }
        System.out.println(ripe.negate().test(m));
    }
}
