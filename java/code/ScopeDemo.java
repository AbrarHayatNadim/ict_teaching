public class ScopeDemo {
    public static void main(String[] args) {
        int x = 10;
        double half = x / 2.0;              // calculated at the start

        if (x == 10) {
            int y = 20;                     // only known in here
            System.out.println(x + " and " + y);
            x = y * 2;
        }
        // System.out.println(y);           error: y is gone
        System.out.println("x is " + x + ", half is " + half);
    }
}
