public class Maths {
    public static void main(String[] args) {
        double buses = 24 / 10.0;
        System.out.println(Math.floor(buses) + " " + Math.round(buses)
            + " " + Math.ceil(buses));

        System.out.println(Math.sqrt(144) + " " + Math.pow(2, 10));
        System.out.println(Math.max(3, 8) + " " + Math.abs(-5));
        System.out.println(Math.sin(Math.toRadians(90)));
        System.out.println(Math.hypot(3, 4));       // longest side
        System.out.println(Math.floorMod(-1, 7));   // day before Sunday

        try {
            Math.addExact(Integer.MAX_VALUE, 1);
        } catch (ArithmeticException e) {
            System.out.println(e.getMessage());
        }
    }
}
