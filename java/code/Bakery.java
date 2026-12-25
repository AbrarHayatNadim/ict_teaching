public class Bakery {
    public static void main(String[] args) {
        int[] sold = new int[4];            // four boxes, all 0
        sold[0] = 30;
        sold[1] = 45;
        sold[3] = 50;

        int total = 0;
        for (int i = 0; i < sold.length; i++)
            total += sold[i];
        System.out.println("total " + total);

        double[] price = {5, 7.5, 12};      // filled at once
        System.out.println(price[2]);
    }
}
