class Fridge implements AutoCloseable {
    private final String name;

    Fridge(String name) {
        this.name = name;
        System.out.println(name + " open");
    }

    void take(boolean phoneRings) {
        if (phoneRings)
            throw new IllegalStateException("phone!");
        System.out.println("milk from " + name);
    }

    @Override
    public void close() {
        System.out.println(name + " closed");
    }
}

public class SelfClosing {
    public static void main(String[] args) {
        try (Fridge a = new Fridge("A"); Fridge b = new Fridge("B")) {
            a.take(false);
            b.take(true);
        } catch (IllegalStateException e) {
            System.out.println("caught: " + e.getMessage());
        }
    }
}
