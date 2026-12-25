interface Opens {
    int MAX = 5;                        // public static final
    void open();
}

interface OpensAndCloses extends Opens {
    void close();
}

class Shop implements OpensAndCloses {
    interface Visitor {                 // nested in a class
        void enter();
    }

    public void open() {
        System.out.println("open for " + MAX + " people");
    }
    public void close() {
        System.out.println("closed");
    }
}

class Guest implements Shop.Visitor {
    public void enter() {
        System.out.println("good morning");
    }
}

public class Growing {
    public static void main(String[] args) {
        Shop s = new Shop();
        s.open();
        new Guest().enter();
        s.close();
        // Opens.MAX = 6;               error: a constant
    }
}
