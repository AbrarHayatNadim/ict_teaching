public class WhereAmI {
    public static void main(String[] args) {
        // the same .class file answers differently on each machine
        String system = System.getProperty("os.name");
        String helper = System.getProperty("java.vm.name");

        System.out.println("I run on " + system);
        System.out.println("with the help of the " + helper);
    }
}
