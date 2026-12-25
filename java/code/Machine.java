import java.io.*;

public class Machine {
    public static void main(String[] args) throws Exception {
        Runtime r = Runtime.getRuntime();
        System.out.println(r.availableProcessors() > 0);
        System.out.println(r.totalMemory() > r.freeMemory());

        ProcessBuilder b = new ProcessBuilder("echo", "hello from echo");
        Process p = b.start();
        try (BufferedReader in = new BufferedReader(
                new InputStreamReader(p.getInputStream()))) {
            System.out.println(in.readLine());
        }
        int exit = p.waitFor();
        System.out.println("exit " + exit);
    }
}
