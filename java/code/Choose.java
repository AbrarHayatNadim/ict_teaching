public class Choose {
    public static void main(String[] args) {
        int a = 12, b = 30;
        int bigger = a > b ? a : b;
        System.out.println(bigger);

        for (int n = 1; n <= 2; n++)
            System.out.println(n + (n == 1 ? " item" : " items"));

        System.out.println(2 + 3 * 4);          // * first
        System.out.println((2 + 3) * 4);        // brackets first
        int x, y, z;
        x = y = z = 100;                        // = from the right
        System.out.println(x + y + z);
    }
}
