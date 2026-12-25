import java.net.*;

public class Address {
    public static void main(String[] args) throws UnknownHostException {
        InetAddress me = InetAddress.getByName("localhost");
        System.out.println(me.getHostAddress());
        System.out.println(me.isLoopbackAddress());

        InetAddress a = InetAddress.getByAddress("shop",
            new byte[] {10, 0, 0, 5});
        System.out.println(a);
        System.out.println(a instanceof Inet4Address);
        System.out.println(a.isSiteLocalAddress());     // a private net
    }
}
