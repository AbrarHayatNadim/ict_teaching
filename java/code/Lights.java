enum Light { RED, YELLOW, GREEN }

public class Lights {
    static String advice(Light l) {
        switch (l) {
            case RED:
                return "stop";
            case GREEN:
                return "go";
            default:
                return "careful";
        }
    }

    public static void main(String[] args) {
        Light now = Light.GREEN;
        System.out.println(now + ": " + advice(now));

        for (Light l : Light.values())          // all of them
            System.out.print(l.ordinal() + "=" + l + " ");
        System.out.println();

        Light read = Light.valueOf("RED");      // from a text
        System.out.println(read == Light.RED);
        System.out.println(read.compareTo(now) < 0);
    }
}
