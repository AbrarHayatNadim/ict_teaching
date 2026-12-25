import java.rmi.*;
import java.rmi.registry.*;
import java.rmi.server.UnicastRemoteObject;

public class FarAway {
    interface Shop extends Remote {                 // what can be called
        int price(String what) throws RemoteException;
    }

    static class ShopServer implements Shop {
        public int price(String what) {
            System.out.println("server: somebody asks for " + what);
            return what.equals("tea") ? 12 : 0;
        }
    }

    public static void main(String[] args) throws Exception {
        ShopServer real = new ShopServer();
        Remote stub = UnicastRemoteObject.exportObject(real, 0);
        Registry book = LocateRegistry.createRegistry(20990);
        book.rebind("shop", stub);                  // into the phone book

        // this part would run on another computer
        Registry there = LocateRegistry.getRegistry("localhost", 20990);
        Shop shop = (Shop) there.lookup("shop");
        System.out.println("client: tea costs " + shop.price("tea"));

        UnicastRemoteObject.unexportObject(real, true);
        UnicastRemoteObject.unexportObject(book, true);
    }
}
