import java.util.*;

public class SortBy {
    static class Person {
        final String name;
        final int age;
        Person(String name, int age) {
            this.name = name;
            this.age = age;
        }
        String getName() { return name; }
        int getAge() { return age; }
        @Override
        public String toString() { return name + age; }
    }

    public static void main(String[] args) {
        List<Person> all = new ArrayList<>(List.of(new Person("Zara", 65),
            new Person("Mina", 30), new Person("Asma", 30)));

        all.sort(Comparator.comparingInt(Person::getAge));
        System.out.println(all);
        all.sort(Comparator.comparing(Person::getName));
        System.out.println(all);
        all.sort(Comparator.comparingInt(Person::getAge).reversed()
            .thenComparing(Person::getName));
        System.out.println(all);
    }
}
