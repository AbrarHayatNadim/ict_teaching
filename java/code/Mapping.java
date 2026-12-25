import java.util.*;
import java.util.stream.*;

public class Mapping {
    static class Guest {
        final String name;
        final int age;
        Guest(String name, int age) {
            this.name = name;
            this.age = age;
        }
    }

    public static void main(String[] args) {
        List<Guest> g = List.of(new Guest("Asma", 30), new Guest("Rafi", 7));
        g.stream().map(x -> x.name.toUpperCase()).forEach(System.out::println);
        System.out.println(g.stream().mapToInt(x -> x.age).sum());
        System.out.println(g.stream().mapToInt(x -> x.age).average().getAsDouble());

        List<List<String>> bags = List.of(List.of("oil"), List.of("tea", "rice"));
        System.out.println(bags.stream().flatMap(List::stream).count());
        IntStream.rangeClosed(1, 3).map(n -> n * n)
            .forEach(n -> System.out.print(n + " "));
        System.out.println();
    }
}
