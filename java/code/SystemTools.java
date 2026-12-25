public class SystemTools {
    public static void main(String[] args) {
        int[] a = {1, 2, 3};
        int[] b = new int[4];
        System.arraycopy(a, 1, b, 0, 2);    // from, at, to, at, how many
        System.out.println(b[0] + " " + b[1] + " " + b[2]);

        long start = System.nanoTime();
        long sum = 0;
        for (int x : b)
            sum += x;
        long time = System.nanoTime() - start;
        System.out.println(sum + ", took time: " + (time > 0));

        System.out.println(System.getProperty("file.separator"));
        System.out.println(System.getProperty("no.such", "nothing"));
        System.out.println(System.getenv("PATH") != null);
        System.exit(0);
    }
}
