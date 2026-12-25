class Restaurant {
    private String spice = "cumin";

    class Cook {                        // inner class
        String secret() {
            return "I use " + spice;    // sees private things
        }
    }

    static class Menu {                 // needs no Restaurant object
        String first = "biryani";
    }

    String ask() {
        Cook c = new Cook();
        return c.secret();
    }
}

public class Inside {
    public static void main(String[] args) {
        Restaurant r = new Restaurant();
        System.out.println(r.ask());
        Restaurant.Menu m = new Restaurant.Menu();
        System.out.println(m.first);
    }
}
