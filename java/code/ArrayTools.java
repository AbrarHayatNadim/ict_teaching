import java.util.*;

public class ArrayTools {
    public static void main(String[] args) {
        int[] a = {3, 1, 2};
        Arrays.sort(a);
        System.out.println(Arrays.toString(a));
        System.out.println(Arrays.binarySearch(a, 3));

        int[] b = Arrays.copyOf(a, 5);          // longer, rest 0
        System.out.println(Arrays.toString(b));
        Arrays.fill(b, 3, 5, 7);
        System.out.println(Arrays.toString(b));
        System.out.println(Arrays.equals(a, new int[] {1, 2, 3}));
        System.out.println(Arrays.mismatch(a, b));

        int[][] t = {{1}, {2, 3}};
        System.out.println(Arrays.deepToString(t));
        System.out.println(Arrays.stream(a).sum());
    }
}
