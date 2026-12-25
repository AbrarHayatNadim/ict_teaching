class Paint {
    String color = "white";
}

public class Passing {
    static void change(int n, Paint p) {
        n = 9;                          // only the copy
        p.color = "blue";               // the real object
        p = new Paint();                // only the copy again
        p.color = "green";
    }

    static Paint mix(Paint a, Paint b) {        // gives an object back
        Paint c = new Paint();
        c.color = a.color + "-" + b.color;
        return c;
    }

    public static void main(String[] args) {
        int n = 5;
        Paint wall = new Paint();
        change(n, wall);
        System.out.println(n + " " + wall.color);
        System.out.println(mix(wall, new Paint()).color);
    }
}
