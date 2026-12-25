public class Counter {
    static int unsafe = 0, safe = 0;
    static final Object KEY = new Object();

    static synchronized void addSafe() {        // a whole method
        safe++;
    }

    static void work() {
        for (int i = 0; i < 100_000; i++) {
            unsafe++;                           // no lock: some get lost
            addSafe();
        }
        synchronized (KEY) {                    // or only a few lines
            System.out.println("one finished");
        }
    }

    public static void main(String[] args) throws InterruptedException {
        Thread a = new Thread(Counter::work), b = new Thread(Counter::work);
        a.start();
        b.start();
        a.join();
        b.join();
        System.out.println("safe:   " + safe);
        System.out.println("unsafe reached 200000: " + (unsafe == 200_000 ? "by luck" : "no, some were lost"));
    }
}
