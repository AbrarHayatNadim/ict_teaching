public class Shortcuts {
    public static void main(String[] args) {
        int money = 100;
        money += 50;
        money -= 30;
        money *= 2;
        System.out.println(money);

        int n = 5, m = 5;
        int rafi = n++;                 // take, then add
        int mitu = ++m;                 // add, then take
        System.out.println(rafi + " " + n);
        System.out.println(mitu + " " + m);
    }
}
