public class Trail {
    static final ThreadLocal<String> POCKET =
        ThreadLocal.withInitial(() -> "empty");

    static void order() {
        pay();
    }

    static void pay() {
        String who = StackWalker.getInstance()
            .walk(s -> s.skip(1).findFirst().get().getMethodName());
        System.out.println("called by " + who);
        throw new IllegalStateException("no money");
    }

    public static void main(String[] args) throws Exception {
        try {
            order();
        } catch (IllegalStateException e) {
            for (StackTraceElement x : e.getStackTrace())
                System.out.println(x.getMethodName() + ", line " + x.getLineNumber());
        }

        POCKET.set("main's key");
        Thread t = new Thread(() -> System.out.println(POCKET.get()));
        t.start();
        t.join();
        System.out.println(POCKET.get());
    }
}
