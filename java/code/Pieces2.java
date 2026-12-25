import java.util.*;

public class Pieces2 {
    public static void main(String[] args) {
        StringTokenizer t = new StringTokenizer("name=Rina;age=70", "=;");
        System.out.println(t.countTokens());
        while (t.hasMoreTokens())
            System.out.print(t.nextToken() + " ");
        System.out.println();

        BitSet open = new BitSet();
        open.set(0);
        open.set(2);
        BitSet market = new BitSet();
        market.set(2, 4);                   // 2 and 3
        System.out.println(open + " " + market);
        open.and(market);                   // open on market days
        System.out.println(open + " " + open.get(0) + " " + open.cardinality());
    }
}
