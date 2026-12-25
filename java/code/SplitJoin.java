public class SplitJoin {
    public static void main(String[] args) {
        String line = "oil,180,liter";
        String[] part = line.split(",");
        int price = Integer.parseInt(part[1]);
        System.out.println(part[0] + ": " + price);

        System.out.println(String.join(" - ", part));
        System.out.println(String.valueOf(3.5) + String.valueOf(true));
        System.out.println("=".repeat(12));
        System.out.println("   ".isBlank());
        System.out.println("one\ntwo".lines().count());
    }
}
