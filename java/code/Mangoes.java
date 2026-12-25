public class Mangoes {
    public static void main(String[] args) {
        int mangoes = 7, children = 2;
        int each = mangoes / children;
        int left = mangoes % children;
        System.out.println(each + " each, " + left + " left");

        System.out.println(7 / 2.0);            // one double is enough
        System.out.println(42.25 % 10);         // works with a point, too

        int hour = 22 + 5;                      // 5 hours after 22:00
        System.out.println("clock: " + hour % 24);
    }
}
