import com.sun.net.httpserver.HttpServer;
import java.net.*;
import java.net.http.*;

public class Client {
    public static void main(String[] args) throws Exception {
        HttpServer s = HttpServer.create(new InetSocketAddress(0), 0);
        s.createContext("/price", x -> {
            String got = new String(x.getRequestBody().readAllBytes());
            byte[] b = (x.getRequestMethod() + " " + got + " 180 taka").getBytes();
            x.sendResponseHeaders(200, b.length);
            x.getResponseBody().write(b);
            x.close();
        });
        s.start();
        URI u = URI.create("http://localhost:" + s.getAddress().getPort() + "/price");

        HttpClient client = HttpClient.newHttpClient();
        HttpRequest q = HttpRequest.newBuilder(u).build();          // GET
        HttpResponse<String> r = client.send(q, HttpResponse.BodyHandlers.ofString());
        System.out.println(r.statusCode() + ": " + r.body());

        HttpRequest post = HttpRequest.newBuilder(u)
            .POST(HttpRequest.BodyPublishers.ofString("oil")).build();
        client.sendAsync(post, HttpResponse.BodyHandlers.ofString())
            .thenAccept(a -> System.out.println("later: " + a.body()))
            .join();
        s.stop(0);
    }
}
