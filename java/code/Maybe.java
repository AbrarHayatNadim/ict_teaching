import java.util.*;

public class Maybe {
    static Optional<String> find(String name) {
        for (String s : List.of("Asma", "Rina"))
            if (s.equals(name))
                return Optional.of(s);
        return Optional.empty();
    }

    public static void main(String[] args) {
        System.out.println(find("Rina").isPresent());
        System.out.println(find("Zorro").orElse("nobody"));
        System.out.println(find("Asma").map(String::length).orElse(0));
        find("Rina").ifPresent(s -> System.out.println("hello " + s));

        OptionalInt big = Arrays.stream(new int[] {3, 9}).max();
        System.out.println(big.getAsInt());
        System.out.println(Optional.ofNullable(null).isPresent());
    }
}
