public class RiceBill {
    public static void main(String[] args) {
        int kg;                         // a tin for a whole number
        int price = 60, total;

        kg = 3;
        total = kg * price;
        System.out.println("Total: " + total);

        price = 70;                     // total does not follow
        System.out.println("Still: " + total);
        total = kg * price;
        System.out.println("Now:   " + total);
    }
}
