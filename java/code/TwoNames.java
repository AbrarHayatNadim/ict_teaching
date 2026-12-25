class Home {
    int rooms = 4;
}

public class TwoNames {
    public static void main(String[] args) {
        Home a = new Home();
        Home b = a;                     // no copy: the same home

        b.rooms = 5;
        System.out.println(a.rooms);
        System.out.println(a == b);

        b = null;                       // b lets go
        System.out.println(a.rooms);
        try {
            System.out.println(b.rooms);
        } catch (NullPointerException e) {
            System.out.println("b holds nothing");
        }
    }
}
