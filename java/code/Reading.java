import java.util.Scanner;

public class Reading {
    public static void main(String[] args) {
        try (Scanner in = new Scanner(System.in)) {
            int n = in.nextInt();
            String s = in.next();
            double d = in.nextDouble();
            in.nextLine();                      // the rest of the line
            System.out.println(n + " " + s + " " + d);
            System.out.println(in.nextLine());
        }

        Scanner t = new Scanner("5, 7, end").useDelimiter(", ");
        int sum = 0;
        while (t.hasNextInt())
            sum += t.nextInt();
        System.out.println(sum + " then " + t.next());
        t.close();
    }
}
