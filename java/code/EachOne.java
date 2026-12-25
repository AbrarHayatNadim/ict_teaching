public class EachOne {
    public static void main(String[] args) {
        String[] names = {"Asma", "Bilu", "Joy"};
        for (String name : names)
            System.out.println("a mango for " + name);

        int[][] marks = {{7, 8}, {9}};
        int sum = 0;
        for (int[] row : marks)             // row by row
            for (int m : row)
                sum += m;
        System.out.println(sum);

        int[] a = {1, 2};
        for (int x : a)
            x = 0;                          // only the copy
        System.out.println(a[0] + a[1]);
    }
}
