import java.io.*;

public class Freezer {
    static class User implements Serializable {
        private static final long serialVersionUID = 1;
        String name = "Rina";
        int age = 70;
        transient String password = "secret";
    }

    public static void main(String[] args) throws Exception {
        ByteArrayOutputStream box = new ByteArrayOutputStream();
        try (ObjectOutputStream out = new ObjectOutputStream(box)) {
            out.writeObject(new User());        // freeze
        }

        try (ObjectInputStream in = new ObjectInputStream(
                new ByteArrayInputStream(box.toByteArray()))) {
            User u = (User) in.readObject();    // thaw
            System.out.println(u.name + " " + u.age);
            System.out.println(u.password);
        }
    }
}
