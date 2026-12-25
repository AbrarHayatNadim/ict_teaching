import java.util.ArrayList;
import java.util.List;

public class Boxes {
    public static void main(String[] args) {
        Integer box = 7;                    // packed by itself
        int n = box + 1;                    // unpacked by itself
        System.out.println(n);

        List<Integer> list = new ArrayList<>();
        list.add(n);
        list.add(100);
        int sum = 0;
        for (int x : list)
            sum += x;
        System.out.println(sum);

        Integer a = 1000, b = 1000;
        System.out.println(a.equals(b));    // the same number
        System.out.println(Integer.parseInt("42") + 1);
        System.out.println(Character.isDigit('5'));
    }
}
