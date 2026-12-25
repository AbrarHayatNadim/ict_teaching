class Grandmother {
    Grandmother() {
        System.out.println("1. grandmother");
    }
}

class Mother extends Grandmother {
    Mother() {
        System.out.println("2. mother");    // super() is added by Java
    }
}

class Daughter extends Mother {
    Daughter() {
        System.out.println("3. daughter");
    }
}

public class Generations {
    public static void main(String[] args) {
        Daughter d = new Daughter();
        System.out.println(d instanceof Grandmother);
    }
}
