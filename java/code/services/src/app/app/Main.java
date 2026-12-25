package app;

import app.api.Greeter;
import java.util.ServiceLoader;

public class Main {
    public static void main(String[] args) {
        int n = 0;
        for (Greeter g : ServiceLoader.load(Greeter.class)) {
            System.out.println(g.greet());
            n++;
        }
        System.out.println(n + " found");
    }
}
