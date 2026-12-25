interface NumberRule {                  // exactly one method
    int use(int n);
}

public class FirstLambda {
    public static void main(String[] args) {
        NumberRule twice = n -> n * 2;
        NumberRule plusOne = n -> n + 1;

        System.out.println(twice.use(3));
        System.out.println(plusOne.use(3));

        Runnable hello = () -> System.out.println("no input");
        hello.run();
    }
}
