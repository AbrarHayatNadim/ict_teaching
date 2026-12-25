import java.util.concurrent.*;

public class Meeting {
    public static void main(String[] args) throws Exception {
        CountDownLatch bus = new CountDownLatch(3);
        for (int i = 0; i < 3; i++)
            new Thread(bus::countDown).start();
        bus.await();                                // until the count is 0
        System.out.println("bus leaves, count " + bus.getCount());

        CyclicBarrier table = new CyclicBarrier(2,
            () -> System.out.println("both are here: next course"));
        Runnable eater = () -> {
            try {
                table.await();                      // soup
                table.await();                      // rice
            } catch (InterruptedException | BrokenBarrierException e) {
                System.out.println(e);
            }
        };
        Thread a = new Thread(eater), b = new Thread(eater);
        a.start();
        b.start();
        a.join();
        b.join();

        Exchanger<String> swap = new Exchanger<>();
        Thread c = new Thread(() -> {
            try {
                swap.exchange("sugar");
            } catch (InterruptedException e) {
                System.out.println(e);
            }
        });
        c.start();
        System.out.println("I gave salt and got " + swap.exchange("salt"));

        Phaser p = new Phaser(1);
        System.out.println("phase " + p.getPhase());
        p.arriveAndAwaitAdvance();
        System.out.println("phase " + p.getPhase());
        p.arriveAndDeregister();
    }
}
