public class TeaStall {
    static void tea() {
        System.out.println("plain tea");
    }

    static void tea(int sugar) {
        System.out.println("tea with " + sugar + " sugar");
    }

    static void tea(String kind) {
        System.out.println(kind + " tea");
    }

    static void tea(double liters) {
        System.out.println(liters + " liters of tea");
    }

    public static void main(String[] args) {
        tea();
        tea(2);
        tea("milk");
        tea(1.5);
    }
}
