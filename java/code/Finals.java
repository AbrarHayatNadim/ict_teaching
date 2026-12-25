public class Finals {
    static final int MAX_TRIES = 3;

    public static void main(String[] args) {
        final int year = 1971;
        // year = 1972;                 error: final
        final int[] marks = {5, 6};
        marks[0] = 9;                   // the inside may change
        // marks = new int[2];          error: the name may not

        for (int i = 1; i <= MAX_TRIES; i++)
            System.out.println("try " + i);
        System.out.println(year + " " + marks[0] + " " + marks.length);
    }
}
