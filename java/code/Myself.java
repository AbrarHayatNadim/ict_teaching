class Person {
    String name;
    byte[] photo = new byte[1_000_000];

    Person(String name) {
        this.name = name;           // field = parameter
    }

    Person self() {
        return this;                // "I myself"
    }
}

public class Myself {
    public static void main(String[] args) {
        Person p = new Person("Asma");
        System.out.println(p.self() == p);
        for (int i = 1; i <= 3; i++)
            p = new Person("guest " + i);   // the old one is garbage
        System.out.println(p.name);
    }
}
