package greet.words;

import greet.secret.Spice;

public class Hello {
    public static String to(String name) {
        return "Hello, " + name + Spice.MARK;
    }
}
