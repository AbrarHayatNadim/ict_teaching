public class Stove {
    static String cook(boolean burns) {
        try {
            System.out.println("cooking");
            if (burns)
                throw new RuntimeException("burnt");
            return "curry";
        } catch (RuntimeException e) {
            return "bread";
        } finally {
            System.out.println("stove off");    // always
        }
    }

    public static void main(String[] args) {
        System.out.println(cook(false));
        System.out.println(cook(true));
    }
}
