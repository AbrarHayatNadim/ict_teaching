package shop;

import kitchen.Menu;            // now "Menu" is enough

public class Main {
    public static void main(String[] args) {
        Menu m = new Menu();
        System.out.println("Today: " + m.today());
    }
}
