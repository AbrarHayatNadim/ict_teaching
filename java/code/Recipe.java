class Family {
    final void cook() {                 // the order is fixed
        wash();
        spice();
    }
    void wash() {
        System.out.println("wash the rice");
    }
    void spice() {                      // may be changed
        System.out.println("add salt");
    }
}

final class Young extends Family {      // and nobody extends Young
    @Override
    void spice() {
        System.out.println("add cardamom");
    }
    // void cook() { }                  error: cook is final
}

public class Recipe {
    public static void main(String[] args) {
        new Young().cook();
    }
}
