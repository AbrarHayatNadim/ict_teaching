import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.concurrent.locks.ReentrantLock;

public class SafeThings {
    public static void main(String[] args) throws InterruptedException {
        ConcurrentHashMap<String, Integer> map = new ConcurrentHashMap<>();
        AtomicInteger clicks = new AtomicInteger();
        ReentrantLock lock = new ReentrantLock();
        int[] money = {0};

        Runnable job = () -> {
            for (int i = 0; i < 10_000; i++) {
                clicks.incrementAndGet();
                map.merge("tea", 1, Integer::sum);
                lock.lock();
                try {
                    money[0]++;
                } finally {
                    lock.unlock();
                }
            }
        };
        Thread a = new Thread(job), b = new Thread(job);
        a.start();
        b.start();
        a.join();
        b.join();
        System.out.println(clicks + " " + map + " " + money[0]);

        BlockingQueue<String> q = new ArrayBlockingQueue<>(1);
        new Thread(() -> {
            try {
                Thread.sleep(50);
                q.put("a letter");
            } catch (InterruptedException e) {
                System.out.println(e);
            }
        }).start();
        System.out.println("waited for " + q.take());   // waits by itself
        System.out.println(lock.tryLock());
    }
}
