import java.io.*;
import java.net.*;

public class PhoneCall {
    static void serve(ServerSocket door) {
        try (Socket s = door.accept();              // wait for a call
             BufferedReader in = new BufferedReader(
                 new InputStreamReader(s.getInputStream()));
             PrintWriter out = new PrintWriter(s.getOutputStream(), true)) {
            String question = in.readLine();
            System.out.println("server heard: " + question);
            out.println("yes, two liters");
        } catch (IOException e) {
            System.out.println("server: " + e);
        }
    }

    public static void main(String[] args) throws Exception {
        try (ServerSocket door = new ServerSocket(0)) {     // any free port
            Thread t = new Thread(() -> serve(door));
            t.start();

            try (Socket s = new Socket("localhost", door.getLocalPort());
                 PrintWriter out = new PrintWriter(s.getOutputStream(), true);
                 BufferedReader in = new BufferedReader(
                     new InputStreamReader(s.getInputStream()))) {
                out.println("is there milk?");
                System.out.println("client heard: " + in.readLine());
            }
            t.join();
        }
    }
}
