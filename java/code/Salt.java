public class Salt {
    public static void main(String[] args) {
        int spoons = 0;
        do {
            spoons++;                       // work first
            System.out.println("salt " + spoons);
        } while (spoons < 2);               // then ask

        int water = 10;
        while (water > 1) {                 // ask first
            water /= 2;
            System.out.println("water " + water);
        }

        while (water > 100)
            System.out.println("never printed");
    }
}
