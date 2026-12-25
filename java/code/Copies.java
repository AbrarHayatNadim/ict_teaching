class Note implements Cloneable {
    int number = 5;
    int[] list = {1, 2};

    @Override
    public Note clone() {
        try {
            return (Note) super.clone();
        } catch (CloneNotSupportedException e) {
            throw new AssertionError(e);
        }
    }
}

public class Copies {
    public static void main(String[] args) {
        Note a = new Note();
        Note b = a.clone();
        b.number = 9;                   // its own
        b.list[0] = 100;                // shared!
        System.out.println(a.number + " " + a.list[0]);

        Class<?> c = a.getClass();
        System.out.println(c.getName() + " < " + c.getSuperclass().getName());
        System.out.println(c.getInterfaces()[0].getSimpleName());
    }
}
