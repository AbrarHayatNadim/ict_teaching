public class Robust {
    public static void main(String[] args) {
        int[] box = {10, 20, 30};

        System.out.println(box[2]);
        try {
            System.out.println(box[7]);     // there is no box 7
        } catch (ArrayIndexOutOfBoundsException e) {
            System.out.println("Java noticed: " + e.getMessage());
        }
        System.out.println("and the program goes on");
    }
}
