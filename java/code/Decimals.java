public class Decimals {
    public static void main(String[] args) {
        double radius = 1.5;                    // metres
        double area = Math.PI * radius * radius;
        System.out.println("round table: " + area);

        double sum = 0.1 + 0.2;
        System.out.println(sum);
        System.out.println(sum == 0.3);
        System.out.println(Math.abs(sum - 0.3) < 0.000001);

        float small = 1.1f;                     // f means float
        System.out.println(small);
    }
}
