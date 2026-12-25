public class NumberTools {
    public static void main(String[] args) {
        int n = Integer.parseInt("42");
        System.out.println(Integer.toBinaryString(n));
        System.out.println(Integer.toHexString(255));
        System.out.println(Integer.parseInt("101010", 2));
        System.out.println(Integer.bitCount(n) + " bits on");

        double bad = 0.0 / 0.0, big = 1 / 0.0;
        System.out.println(bad + " " + big);
        System.out.println((bad == bad) + " " + Double.isNaN(bad));

        System.out.println(Character.isLetter('ক'));
        System.out.println(Character.toUpperCase('q'));
        System.out.println(Boolean.parseBoolean("TRUE"));
    }
}
