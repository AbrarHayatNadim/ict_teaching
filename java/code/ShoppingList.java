import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;

public class ShoppingList {
    public static void main(String[] args) throws IOException {
        BufferedReader in = new BufferedReader(
            new InputStreamReader(System.in));
        int n = 0;
        String line = in.readLine();
        while (line != null && !line.equals("stop")) {
            n++;
            System.out.println(n + ". " + line);
            line = in.readLine();
        }
        int c = in.read();                  // one single character
        System.out.println("then came " + (char) c);
    }
}
