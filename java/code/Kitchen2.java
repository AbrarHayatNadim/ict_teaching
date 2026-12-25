class Counter2 {
    private int plate;
    private boolean full = false;

    synchronized void put(int n) throws InterruptedException {
        while (full)
            wait();                     // sleep until it is free
        plate = n;
        full = true;
        System.out.println("cook puts   " + n);
        notify();                       // wake the other one
    }

    synchronized int take() throws InterruptedException {
        while (!full)
            wait();                     // sleep until there is one
        full = false;
        System.out.println("waiter takes " + plate);
        notify();
        return plate;
    }
}

public class Kitchen2 {
    public static void main(String[] args) throws InterruptedException {
        Counter2 c = new Counter2();
        Thread cook = new Thread(() -> {
            try {
                for (int i = 1; i <= 3; i++)
                    c.put(i);
            } catch (InterruptedException e) {
                System.out.println("stopped");
            }
        });
        cook.start();
        for (int i = 1; i <= 3; i++)
            c.take();
        cook.join();
    }
}
