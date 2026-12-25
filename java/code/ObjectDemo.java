class Dot {
    int x, y;

    Dot(int x, int y) {
        this.x = x;
        this.y = y;
    }

    @Override
    public String toString() {
        return "(" + x + ", " + y + ")";
    }

    @Override
    public boolean equals(Object o) {
        return o instanceof Dot && ((Dot) o).x == x && ((Dot) o).y == y;
    }

    @Override
    public int hashCode() {
        return 31 * x + y;
    }
}

public class ObjectDemo {
    public static void main(String[] args) {
        Object a = new Dot(3, 4);       // Object can hold anything
        Dot b = new Dot(3, 4);
        System.out.println(a);          // uses toString
        System.out.println(a == b);
        System.out.println(a.equals(b));
        System.out.println(a.getClass().getName());
    }
}
