interface Greeter {
    String name();

    default String greet() {            // ready to use
        return polite(name());
    }

    private String polite(String n) {   // a helper inside
        return "Hello, I am " + n;
    }

    static Greeter shy() {              // belongs to the interface
        return new Old();
    }
}

class Old implements Greeter {
    public String name() {
        return "Old";
    }
}

class New implements Greeter {
    public String name() {
        return "New";
    }
    public String greet() {
        return "Assalamu alaikum, " + name() + " here";
    }
}

public class Greeters {
    public static void main(String[] args) {
        System.out.println(new Old().greet());
        System.out.println(new New().greet());
        System.out.println(Greeter.shy().name());
    }
}
