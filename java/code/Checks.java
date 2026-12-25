import static java.lang.Math.sqrt;      // no "Math." needed

class Room {
    int length, width;

    Room(int length, int width) {
        this.length = length;
        this.width = width;
    }

    Room(int side) {
        this(side, side);               // the other constructor
    }
}

public class Checks {
    static void setAge(int age) {
        assert age >= 0 : "age " + age;
        System.out.println("age " + age);
    }

    public static void main(String[] args) {
        System.out.println(sqrt(9));
        Room r = new Room(4);
        System.out.println(r.length * r.width);
        setAge(70);
        try {
            setAge(-5);
        } catch (AssertionError e) {
            System.out.println("assert: " + e.getMessage());
        }
    }
}
