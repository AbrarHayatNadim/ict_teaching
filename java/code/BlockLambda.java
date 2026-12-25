interface Rule<T> {                     // for any kind
    T use(T x);
}

public class BlockLambda {
    public static void main(String[] args) {
        Rule<Integer> factorial = n -> {
            int result = 1;
            for (int i = 1; i <= n; i++)
                result *= i;
            return result;
        };
        System.out.println(factorial.use(4));

        Rule<String> backwards = s -> {
            String r = "";
            for (int i = s.length() - 1; i >= 0; i--)
                r += s.charAt(i);
            return r;
        };
        System.out.println(backwards.use("cha"));
    }
}
