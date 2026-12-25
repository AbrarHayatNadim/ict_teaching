public class Counting {
    public static void main(String[] args) {
        for (int i = 3; i > 0; i--)
            System.out.print(i + " ");
        System.out.println("go!");

        for (int a = 1, b = 5; a < b; a++, b--)     // two counters
            System.out.println(a + " and " + b);

        int n = 97;
        boolean prime = true;
        for (int d = 2; d * d <= n; d++)
            if (n % d == 0)
                prime = false;
        System.out.println(n + " is prime: " + prime);
    }
}
