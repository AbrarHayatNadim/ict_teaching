public class TinyPage {
    /** What a servlet does, in one line: make a page for one visitor. */
    static String page(String visitor) {
        return "<h1>Hello, " + visitor + "</h1>";
    }

    public static void main(String[] args) {
        String a = page("Rina");
        System.out.println(a);
        String b = page("Karim");
        System.out.println(b);
    }
}
