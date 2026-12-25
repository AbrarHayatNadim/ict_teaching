import java.util.concurrent.*;

public class Halves {
    static class Sum extends RecursiveTask<Long> {
        private static final long serialVersionUID = 1;
        private final int from, to;

        Sum(int from, int to) {
            this.from = from;
            this.to = to;
        }

        @Override
        protected Long compute() {
            if (to - from < 100) {                  // small enough
                long s = 0;
                for (int i = from; i <= to; i++)
                    s += i;
                return s;
            }
            int middle = (from + to) / 2;
            Sum left = new Sum(from, middle), right = new Sum(middle + 1, to);
            left.fork();                            // somebody else
            return right.compute() + left.join();   // I and he
        }
    }

    public static void main(String[] args) {
        ForkJoinPool pool = ForkJoinPool.commonPool();
        System.out.println(pool.invoke(new Sum(1, 1000)));
        Sum later = new Sum(1, 10);
        pool.execute(later);
        System.out.println(later.join() + " " + later.isCompletedNormally());
    }
}
