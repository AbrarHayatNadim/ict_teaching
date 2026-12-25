import java.io.IOException;
import java.nio.*;
import java.nio.channels.FileChannel;
import java.nio.file.*;

public class Channels {
    public static void main(String[] args) throws IOException {
        Path p = Path.of("abc.bin");
        ByteBuffer cart = ByteBuffer.allocate(8);
        cart.put((byte) 'A').put((byte) 'B').put((byte) 'C');
        System.out.println(cart.position() + " " + cart.limit());
        cart.flip();
        System.out.println(cart.position() + " " + cart.limit());

        try (FileChannel c = FileChannel.open(p, StandardOpenOption.CREATE,
                StandardOpenOption.WRITE, StandardOpenOption.READ)) {
            c.write(cart);
            MappedByteBuffer m = c.map(FileChannel.MapMode.READ_WRITE, 0, 3);
            m.put(0, (byte) 'X');               // changes the file itself
        }
        System.out.println(Files.readString(p));
        Files.delete(p);
    }
}
