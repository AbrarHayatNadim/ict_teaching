public class AddAll {
    static int add(String title, int... numbers) {
        int total = 0;
        for (int n : numbers)
            total += n;
        System.out.println(title + ": " + numbers.length + " numbers, " + total);
        return total;
    }

    public static void main(String[] args) {
        add("three", 4, 5, 6);
        add("none");
        int[] ready = {1, 2};
        add("an array", ready);
        var all = add("one", 9);            // var works here too
        System.out.println(all);
    }
}
