class Adder implements Runnable {
    int from, to;
    long sum;

    Adder(int from, int to) {
        this.from = from;
        this.to = to;
    }

    public void run() {
        for (int i = from; i <= to; i++)
            sum += i;
    }
}

public class Joining {
    public static void main(String[] args) throws InterruptedException {
        Adder a = new Adder(1, 500), b = new Adder(501, 1000);
        Thread x = new Thread(a), y = new Thread(b);
        x.setPriority(Thread.MAX_PRIORITY);     // only a wish
        x.start();
        y.start();

        x.join();                               // wait for both
        y.join();
        System.out.println("still busy: " + (x.isAlive() || y.isAlive()));
        System.out.println(a.sum + " + " + b.sum + " = " + (a.sum + b.sum));
    }
}
