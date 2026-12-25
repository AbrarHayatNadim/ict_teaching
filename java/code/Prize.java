public class Prize {
    public static void main(String[] args) {
        int i;

        for (i = 1; i <= 4; i = i + 1) {
            System.out.println("child " + i);
            if (i == 3) {                       // a block of two lines
                System.out.println("  clap!");
                System.out.println("  here is your prize");
            }
        }
        System.out.println("the end, i is " + i);
    }
}
