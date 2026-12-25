public class VarDemo {
    public static void main(String[] args) {
        var kg = 3;                         // int
        var price = 62.5;                   // double
        var name = "rice";                  // String
        var boxes = new int[2];             // int[]

        boxes[0] = kg;
        // kg = "three";                    error: kg is an int
        System.out.println(name + ": " + kg * price);
        for (var i = 0; i < boxes.length; i++)
            System.out.println(boxes[i]);
    }
}
