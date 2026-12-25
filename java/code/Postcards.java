import java.net.*;

public class Postcards {
    public static void main(String[] args) throws Exception {
        try (DatagramSocket receiver = new DatagramSocket(0);
             DatagramSocket sender = new DatagramSocket()) {
            receiver.setSoTimeout(500);         // don't wait for ever

            byte[] text = "Greetings from Dhaka".getBytes();
            DatagramPacket card = new DatagramPacket(text, text.length,
                InetAddress.getByName("localhost"), receiver.getLocalPort());
            sender.send(card);

            DatagramPacket in = new DatagramPacket(new byte[100], 100);
            receiver.receive(in);
            System.out.println(new String(in.getData(), 0, in.getLength()));
            try {
                receiver.receive(in);           // no second card comes
            } catch (SocketTimeoutException e) {
                System.out.println("nothing more arrived");
            }
        }
    }
}
