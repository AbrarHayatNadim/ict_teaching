import java.util.concurrent.Semaphore;
import java.util.concurrent.atomic.AtomicInteger;

public class CarPark {
    static final Semaphore PLACES = new Semaphore(2);
    static final AtomicInteger inside = new AtomicInteger(), most = new AtomicInteger();

    static void car() {
        try {
            PLACES.acquire();                   // take a permit or wait
            try {
                int now = inside.incrementAndGet();
                most.accumulateAndGet(now, Math::max);
                Thread.sleep(50);
                inside.decrementAndGet();
            } finally {
                PLACES.release();               // in any case
            }
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }

    public static void main(String[] args) throws InterruptedException {
        Thread[] t = new Thread[6];
        for (int i = 0; i < t.length; i++) {
            t[i] = new Thread(CarPark::car);
            t[i].start();
        }
        for (Thread x : t)
            x.join();
        System.out.println("6 cars came, never more than " + most + " inside");
    }
}
