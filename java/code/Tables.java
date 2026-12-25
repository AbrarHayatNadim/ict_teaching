public class Tables {
    public static void main(String[] args) {
        int[][] t = {
            {1, 2, 3},
            {4, 5}                          // a shorter row
        };
        System.out.println(t[0][2]);
        System.out.println(t.length + " rows, the second has " + t[1].length);

        int[][] steps = new int[3][];       // rows come later
        for (int r = 0; r < 3; r++)
            steps[r] = new int[r + 1];
        System.out.println(steps[2].length);
    }
}
