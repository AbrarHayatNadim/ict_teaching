interface Guest {                       // three promises
    void comes();
    void eats();
    void leaves();
}

class GuestAdapter implements Guest {   // all of them, empty
    public void comes() { }
    public void eats() { }
    public void leaves() { }
}

public class Adapters {
    static void party(Guest g) {
        g.comes();
        g.eats();
        g.leaves();
    }

    public static void main(String[] args) {
        Guest hungry = new GuestAdapter() {     // no name, on the spot
            @Override
            public void eats() {
                System.out.println("two plates of biryani");
            }
        };
        party(hungry);
        System.out.println(hungry.getClass().getName());
    }
}
