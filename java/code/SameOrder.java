public class SameOrder {
    static final Object SPOON = new Object(), POT = new Object();

    static void cook(String who) {
        synchronized (SPOON) {              // everybody: spoon first
            synchronized (POT) {            // then the pot
                System.out.println(who + " cooks");
            }
        }
        // If one of them took POT first, both could wait for ever.
    }

    public static void main(String[] args) throws InterruptedException {
        Thread a = new Thread(() -> cook("A"));
        Thread b = new Thread(() -> cook("B"));
        a.start();
        a.join();
        b.start();
        b.join();
        System.out.println("nobody is stuck");
    }
}
