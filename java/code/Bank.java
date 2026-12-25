class Account {
    private int balance = 100;          // only this class

    public boolean deposit(int amount) {
        if (amount <= 0)
            return false;               // the check nobody can avoid
        balance += amount;
        return true;
    }

    public int getBalance() {
        return balance;
    }
}

public class Bank {
    public static void main(String[] args) {
        Account a = new Account();
        System.out.println(a.deposit(50));
        System.out.println(a.deposit(-500));
        // a.balance = 1000000;         error: private
        System.out.println(a.getBalance());
    }
}
