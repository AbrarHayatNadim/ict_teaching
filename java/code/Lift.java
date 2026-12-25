public class Lift {
    static void go(String button) {
        switch (button) {
            case "1":
                System.out.println("shop");
                break;
            case "2":
                System.out.println("doctor");
                break;
            case "3":                   // no break: falls through
            case "4":
                System.out.println("roof");
                break;
            default:
                System.out.println("no such floor");
        }
    }

    public static void main(String[] args) {
        go("2");
        go("3");
        go("9");
    }
}
