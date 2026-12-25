public class Sizes {
    public static void main(String[] args) {
        byte age = 80;
        short sacks = 20000;
        int people = 170000000;             // Bangladesh
        long world = 8000000000L;           // L means long

        System.out.println(age + " " + sacks);
        System.out.println(world / people + " times as many");

        int top = Integer.MAX_VALUE;
        System.out.println(top);
        top = top + 1;                      // runs over!
        System.out.println(top);
    }
}
