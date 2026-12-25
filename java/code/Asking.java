class Beast { }

class MilkCow extends Beast {
    void milk() {
        System.out.println("2 liters");
    }
}

class Login {
    String user = "rina";
    transient String password = "secret";   // never stored
    volatile boolean active = true;         // seen by all threads
}

public class Asking {
    static void use(Object x) {
        if (x instanceof MilkCow) {
            MilkCow c = (MilkCow) x;        // safe
            c.milk();
        } else {
            System.out.println("no milk from " + x);
        }
    }

    public static void main(String[] args) {
        use(new MilkCow());
        use("a text");
        System.out.println(null instanceof Object);
        System.out.println(new Login().user);
    }
}
