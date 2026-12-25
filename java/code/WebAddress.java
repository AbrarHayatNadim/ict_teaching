import com.sun.net.httpserver.HttpServer;
import java.net.*;
import java.nio.charset.StandardCharsets;

public class WebAddress {
    public static void main(String[] args) throws Exception {
        URI u = new URI("https://shop.bd:8443/tea/list?n=2#top");
        System.out.println(u.getScheme() + " | " + u.getHost() + " | " + u.getPort());
        System.out.println(u.getPath() + " | " + u.getQuery() + " | " + u.getFragment());
        System.out.println(URLEncoder.encode("green tea", StandardCharsets.UTF_8));

        HttpServer shop = HttpServer.create(new InetSocketAddress(0), 0);
        shop.createContext("/tea", x -> {               // our own tiny server
            byte[] page = "<b>tea</b>".getBytes();
            x.getResponseHeaders().add("Set-Cookie", "guest=7");
            x.sendResponseHeaders(200, page.length);
            x.getResponseBody().write(page);
            x.close();
        });
        shop.start();

        CookieManager jar = new CookieManager();
        CookieHandler.setDefault(jar);
        URL url = new URL("http://localhost:" + shop.getAddress().getPort() + "/tea");
        HttpURLConnection c = (HttpURLConnection) url.openConnection();
        System.out.println(c.getResponseCode() + " " + c.getContentLength());
        System.out.println(new String(c.getInputStream().readAllBytes()));
        System.out.println(jar.getCookieStore().getCookies());

        HttpURLConnection d = (HttpURLConnection) new URL(url, "/gold").openConnection();
        System.out.println(d.getResponseCode());
        shop.stop(0);
    }
}
