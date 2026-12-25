import java.util.*;
import java.util.concurrent.*;

public class Laundry {
    static class Sum implements Callable<Integer> {
        private final int to;
        Sum(int to) {
            this.to = to;
        }
        public Integer call() {                 // like run, with an answer
            int s = 0;
            for (int i = 1; i <= to; i++)
                s += i;
            return s;
        }
    }

    public static void main(String[] args) throws Exception {
        ExecutorService team = Executors.newFixedThreadPool(2);
        Future<Integer> a = team.submit(new Sum(100));      // receipts
        Future<Integer> b = team.submit(new Sum(10));
        System.out.println("other things meanwhile");
        System.out.println(a.get() + " " + b.get());        // may wait

        List<Callable<String>> jobs = List.of(() -> "shirt", () -> "sari");
        for (Future<String> f : team.invokeAll(jobs))
            System.out.println(f.get(1, TimeUnit.SECONDS) + " clean");

        team.shutdown();                        // no new jobs
        System.out.println(team.awaitTermination(1, TimeUnit.SECONDS));
        System.out.println(TimeUnit.HOURS.toMinutes(2) + " minutes");
    }
}
