abstract class Shape {
    abstract double area();             // no body: must be filled in

    void tell() {                       // normal methods are allowed
        System.out.println("area " + area());
    }
}

class Circle extends Shape {
    double r;
    Circle(double r) {
        this.r = r;
    }
    double area() {
        return 3 * r * r;               // roughly
    }
}

class Rect extends Shape {
    double w = 4, h = 5;
    double area() {
        return w * h;
    }
}

public class Shapes {
    public static void main(String[] args) {
        Shape a = new Circle(2);
        Shape b = new Rect();
        a.tell();
        b.tell();
    }
}
