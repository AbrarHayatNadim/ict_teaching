package city;

public class Son extends home.Parent {
    void tell() {
        System.out.println(land);           // protected: allowed
        System.out.println(road);           // public: allowed
    }

    public static void main(String[] args) {
        new Son().tell();
    }
}
