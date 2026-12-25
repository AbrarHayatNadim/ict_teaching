public class Polite {
    static volatile boolean stop = false;       // the flag

    public static void main(String[] args) throws InterruptedException {
        Thread t = new Thread(() -> {
            while (!stop) {
                try {
                    Thread.sleep(20);
                } catch (InterruptedException e) {
                    return;
                }
            }
            System.out.println("tidying up");
        });
        System.out.println(t.getState());
        t.start();
        Thread.sleep(200);
        System.out.println(t.isAlive() ? "working" : "ended");
        stop = true;                            // please stop
        t.join();
        System.out.println(t.getState());
    }
}
