public class Net {
    public static void main(String[] args) {
        int sweets = 12, children = 0;

        try {
            int each = sweets / children;       // trouble!
            System.out.println("never printed " + each);
        } catch (ArithmeticException e) {
            System.out.println("caught: " + e);
            System.out.println("message: " + e.getMessage());
        }
        System.out.println("the show goes on");

        int[] a = new int[2];
        a[5] = 1;                               // no net here
        System.out.println("never printed");
    }
}
