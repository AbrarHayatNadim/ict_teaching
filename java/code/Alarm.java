public class Alarm {
    static void setAge(int age) {
        if (age < 0)
            throw new IllegalArgumentException("age " + age + "?");
        System.out.println("age " + age);
    }

    static void sail(boolean storm) throws Exception {  // announced
        if (storm)
            throw new Exception("storm");
        System.out.println("sailing");
    }

    public static void main(String[] args) {
        try {
            setAge(70);
            setAge(-5);
        } catch (IllegalArgumentException e) {
            System.out.println(e.getMessage());
        }
        try {                           // the compiler demands this
            sail(false);
            sail(true);
        } catch (Exception e) {
            System.out.println("stay at home: " + e.getMessage());
        }
    }
}
