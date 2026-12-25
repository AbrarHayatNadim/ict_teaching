class Cooker {
    private boolean hot = false;        // hidden inside

    void cook() {                       // the button
        hot = true;
        System.out.println("Cooking rice, hot: " + hot);
    }
}

class FastCooker extends Cooker {       // takes over everything
    @Override
    void cook() {
        System.out.println("Quick rice in 10 minutes");
    }
}

public class Kitchen {
    public static void main(String[] args) {
        Cooker old = new Cooker();
        Cooker fresh = new FastCooker();
        old.cook();                     // one word...
        fresh.cook();                   // ...two ways
    }
}
