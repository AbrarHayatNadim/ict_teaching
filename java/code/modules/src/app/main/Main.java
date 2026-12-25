package main;

import greet.words.Hello;

public class Main {
    public static void main(String[] args) {
        System.out.println(Hello.to("Grandma"));
        System.out.println(Main.class.getModule());
    }
}
