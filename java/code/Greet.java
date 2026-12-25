public class Greet {
    public static void main(String[] args) {
        String name = args[0];
        int times = Integer.parseInt(args[1]);  // text to number

        for (int i = 0; i < times; i++)
            System.out.print(name + " ");
        System.out.println();

        System.out.println(name.length() + " " + name.charAt(0));
        String again = new String("Rina");
        System.out.println(name.equals(again));     // same letters
        System.out.println(name == again);          // same object?
    }
}
