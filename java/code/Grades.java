public class Grades {
    static String grade(int mark) {
        if (mark >= 80)
            return "A+";
        else if (mark >= 70)
            return "A";
        else if (mark >= 33)
            return "pass";
        else
            return "try again";
    }

    public static void main(String[] args) {
        System.out.println(grade(72));
        System.out.println(grade(20));
    }
}
