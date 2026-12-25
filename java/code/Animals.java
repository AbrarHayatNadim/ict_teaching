class Animal {
    void speak() {
        System.out.println("...");
    }
}

class Cow extends Animal {
    @Override
    void speak() {
        System.out.println("Moo");
    }
}

class Cat extends Animal {
    @Override
    void speak() {
        System.out.println("Meow");
    }
}

public class Animals {
    public static void main(String[] args) {
        Animal[] farm = {new Cow(), new Cat(), new Animal()};
        for (Animal a : farm)
            a.speak();                  // decided while running
    }
}
