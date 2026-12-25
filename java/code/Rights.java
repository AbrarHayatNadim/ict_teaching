public class Rights {
    static final int READ = 4, WRITE = 2, RUN = 1;

    static String bits(int n) {
        return Integer.toBinaryString(n);
    }

    public static void main(String[] args) {
        int rights = READ;
        rights = rights | WRITE;            // switch on
        System.out.println(rights + " = " + bits(rights));

        System.out.println((rights & RUN) != 0);
        rights = rights & ~READ;            // switch off
        System.out.println(bits(rights));
        rights = rights ^ RUN;              // turn over
        System.out.println(bits(rights));
    }
}
