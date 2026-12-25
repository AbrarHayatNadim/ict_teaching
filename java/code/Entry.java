public class Entry {
    static boolean olderThanFive(int age) {
        System.out.println("  (asking the age)");
        return age > 5;
    }

    public static void main(String[] args) {
        boolean ticket = false;
        int age = 8;

        System.out.println(ticket && olderThanFive(age));
        ticket = true;
        System.out.println(ticket && olderThanFive(age));
        System.out.println(ticket || olderThanFive(age));
        System.out.println(!ticket);
    }
}
