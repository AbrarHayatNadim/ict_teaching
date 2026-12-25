public class Pouring {
    public static void main(String[] args) {
        int kg = 3;
        double wide = kg;                   // by itself
        int cut = (int) 3.9;                // by order
        System.out.println(wide + " " + cut);

        byte small = (byte) 300;            // only 300 - 256 fits
        System.out.println(small);

        byte b = 50;
        b = (byte) (b * 2);                 // b * 2 is an int
        System.out.println(b);

        int done = 1, all = 3;
        System.out.println(done / all * 100);
        System.out.println(100.0 * done / all);
    }
}
