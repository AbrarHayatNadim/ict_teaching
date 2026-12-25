class Box {
    double width, height, depth;

    void setSize(double w, double h, double d) {    // no answer
        width = w;
        height = h;
        depth = d;
    }

    double volume() {                               // gives an answer
        return width * height * depth;
    }
}

public class BoxVolume {
    public static void main(String[] args) {
        Box box = new Box();
        box.setSize(2, 3, 4);
        double v = box.volume();
        System.out.println("volume " + v);
    }
}
