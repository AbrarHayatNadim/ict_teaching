class Child {
    String name;
    int age;

    Child(String n) {               // constructor: no void, no int
        name = n;
        age = 0;
        System.out.println("welcome " + name);
    }

    void birthday() {
        age++;
    }
}

public class Born {
    public static void main(String[] args) {
        Child a = new Child("Rina");
        Child b = new Child("Rafi");
        a.birthday();
        System.out.println(a.name + " " + a.age);
        System.out.println(b.name + " " + b.age);
    }
}
