interface CanFly {
    void fly();                         // a promise, no body
}

interface HasName {
    String name();
}

class Drone implements CanFly, HasName {    // two promises
    public void fly() {
        System.out.println("bzzz");
    }
    public String name() {
        return "drone";
    }
}

class Pilot implements CanFly {
    public void fly() {
        System.out.println("fasten seat belts");
    }
}

public class Flying {
    public static void main(String[] args) {
        CanFly[] all = {new Drone(), new Pilot()};
        for (CanFly x : all)
            x.fly();
        HasName n = new Drone();
        System.out.println(n.name());
    }
}
