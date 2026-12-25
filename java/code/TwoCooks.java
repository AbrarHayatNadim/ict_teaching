class Fish implements Runnable {            // way 1: a job
    public void run() {
        System.out.println("fish by " + Thread.currentThread().getName());
    }
}

class Tea extends Thread {                  // way 2: a thread of its own
    Tea() {
        super("tea maker");
    }
    @Override
    public void run() {
        System.out.println("tea by " + getName());
    }
}

public class TwoCooks {
    public static void main(String[] args) throws InterruptedException {
        Thread t = Thread.currentThread();
        System.out.println("rice by " + t.getName());

        Thread helper = new Thread(new Fish(), "helper");
        helper.start();
        Thread.sleep(100);                  // the main thread naps

        Tea tea = new Tea();
        tea.start();
        Thread.sleep(100);
        System.out.println("all served by " + t.getName());
    }
}
