public class Writing {
    public static void main(String[] args) {
        int normal = 12;
        int hex = 0xC;
        int binary = 0b1100;
        System.out.println(normal == hex && hex == binary);

        int crore = 1_00_00_000;            // underscores are ignored
        System.out.println(crore);
        System.out.println(010);            // careful: octal 8

        System.out.println("Name:\tRina\nShe said \"yes\"");
        System.out.println('\u0995');       // a letter by its number
    }
}
