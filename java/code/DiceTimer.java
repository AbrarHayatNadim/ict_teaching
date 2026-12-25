import java.util.*;

public class DiceTimer {
    public static void main(String[] args) throws InterruptedException {
        Random a = new Random(42), b = new Random(42);
        boolean same = true;
        for (int i = 0; i < 5; i++) {
            int x = a.nextInt(6) + 1, y = b.nextInt(6) + 1;
            same = same && x == y && x >= 1 && x <= 6;
        }
        System.out.println("same seed, same dice: " + same);

        Timer t = new Timer();
        t.schedule(new TimerTask() {
            int n = 0;
            @Override
            public void run() {
                System.out.println("ring " + ++n);
                if (n == 3)
                    cancel();               // this job is over
            }
        }, 50, 50);                         // first after 50 ms, then every 50
        Thread.sleep(400);
        t.cancel();                         // the clock, too
        System.out.println("quiet");
    }
}
