import java.util.List;

public class Newer {
    record Item(String name, int taka) { }      // that is the whole class

    sealed interface Shape permits Circle, Square { }
    record Circle(double r) implements Shape { }
    record Square(double side) implements Shape { }

    static double area(Shape s) {
        return switch (s) {                     // an answer from switch
            case Circle c -> 3.14 * c.r() * c.r();
            case Square q -> q.side() * q.side();
        };
    }

    public static void main(String[] args) {
        Item tea = new Item("tea", 12);
        System.out.println(tea + " " + tea.equals(new Item("tea", 12)));

        String letter = """
            Dear Grandma,
              see you on Friday!
            """;                                // a text block
        System.out.print(letter);

        Object o = "a text";
        if (o instanceof String s && s.length() > 3)    // no cast
            System.out.println(s.toUpperCase());
        System.out.println(List.of(1, 2, 3).stream().map(n -> n * 2).toList());
        System.out.println(area(new Square(3)));
    }
}
