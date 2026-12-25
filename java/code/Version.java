public class Version {
    public static void main(String[] args) {
        Runtime.Version v = Runtime.version();
        int feature = v.feature();              // the big number

        System.out.println("This is Java " + feature);
        if (feature >= 11)
            System.out.println("All lessons will run here");
    }
}
