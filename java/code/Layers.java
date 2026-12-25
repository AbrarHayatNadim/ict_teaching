import java.io.*;

public class Layers {
    public static void main(String[] args) throws IOException {
        try (DataOutputStream out = new DataOutputStream(
                new BufferedOutputStream(new FileOutputStream("d.bin")))) {
            out.writeInt(180);
            out.writeDouble(3.5);
            out.writeBoolean(true);
        }
        System.out.println(new File("d.bin").length() + " bytes");

        try (DataInputStream in = new DataInputStream(
                new BufferedInputStream(new FileInputStream("d.bin")))) {
            System.out.println(in.readInt() + " " + in.readDouble()
                + " " + in.readBoolean());
        }
        try (RandomAccessFile r = new RandomAccessFile("d.bin", "rw")) {
            r.seek(4);                          // jump over the int
            System.out.println(r.readDouble());
        }
        new File("d.bin").delete();
    }
}
