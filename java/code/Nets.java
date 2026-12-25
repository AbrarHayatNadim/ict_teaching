public class Nets {
    static void work(String text, int[] box) {
        try {
            int n = Integer.parseInt(text);
            try {
                System.out.println(100 / n);
                box[n] = 1;
            } catch (ArithmeticException e) {
                System.out.println("inner net: " + e.getMessage());
            }
        } catch (NumberFormatException e) {
            System.out.println("not a number: " + text);
        } catch (Exception e) {                     // everything else
            System.out.println("outer net: " + e.getMessage());
        }
    }

    public static void main(String[] args) {
        int[] box = new int[3];
        work("0", box);
        work("ten", box);
        work("5", box);
    }
}
