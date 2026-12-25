public class Letters {
    public static void main(String[] args) {
        char grade = 'A';
        int number = grade;             // the number behind it
        System.out.println(grade + " is " + number);

        grade++;                        // the next letter
        System.out.println("then comes " + grade);

        boolean open = 10 > 9;          // a comparison gives a boolean
        System.out.println("open: " + open);
        if (open)
            System.out.println("come in");
    }
}
