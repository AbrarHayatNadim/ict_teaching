public class Factorial {
    static int fact(int n) {
        if (n == 1)
            return 1;                   // here it stops
        int smaller = fact(n - 1);      // ask for less
        return n * smaller;
    }

    public static void main(String[] args) {
        System.out.println(fact(3));
        System.out.println(fact(4));
    }
}
