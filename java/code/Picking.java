public class Picking {
    public static void main(String[] args) {
        String[] tree = {"good", "bad", "good", "snake", "good"};
        int taken = 0;
        for (String x : tree) {
            if (x.equals("bad"))
                continue;                   // skip this one
            if (x.equals("snake"))
                break;                      // leave the loop
            taken++;
        }
        System.out.println(taken + " taken");

        outer:                              // a name for the outer loop
        for (int row = 1; row <= 3; row++)
            for (int seat = 1; seat <= 3; seat++)
                if (row * seat == 4) {
                    System.out.println("row " + row + ", seat " + seat);
                    break outer;
                }
    }
}
