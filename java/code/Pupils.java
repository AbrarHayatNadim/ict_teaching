class Pupil {
    static int count = 0;               // one for all
    static final String SCHOOL;
    int mark;                           // one for each

    static {                            // runs once, at the start
        SCHOOL = "B. H. Khan School";
    }

    Pupil(int mark) {
        this.mark = mark;
        count++;
    }

    static void report() {
        System.out.println(SCHOOL + ": " + count);
    }
}

public class Pupils {
    public static void main(String[] args) {
        Pupil.report();                 // no object needed
        Pupil a = new Pupil(7);
        Pupil b = new Pupil(9);
        Pupil.report();
        System.out.println(a.mark + b.mark);
    }
}
