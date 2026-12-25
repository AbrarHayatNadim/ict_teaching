import java.io.IOException;

class PaymentException extends Exception {
    private final int amount;

    PaymentException(int amount, Throwable cause) {
        super("payment failed", cause);
        this.amount = amount;
    }

    int getAmount() {
        return amount;
    }
}

public class Payment {
    static void pay(int amount) throws PaymentException {
        try {
            if (amount > 100)
                throw new IOException("no signal");
            System.out.println("paid " + amount);
        } catch (IOException | IllegalStateException e) {   // two kinds
            throw new PaymentException(amount, e);
        }
    }

    public static void main(String[] args) {
        try {
            pay(50);
            pay(500);
        } catch (PaymentException e) {
            System.out.println(e.getMessage() + ": " + e.getAmount());
            System.out.println("because: " + e.getCause().getMessage());
        }
    }
}
