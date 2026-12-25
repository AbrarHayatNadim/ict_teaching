enum Coin {
    ONE(1), FIVE(5), NOTE(100);         // calls the constructor

    private final int value;

    Coin(int value) {
        this.value = value;
    }

    int worth(int pieces) {
        return pieces * value;
    }
}

public class Coins {
    public static void main(String[] args) {
        int sum = Coin.NOTE.worth(1) + Coin.FIVE.worth(3);
        System.out.println(sum + " taka");

        for (Coin c : Coin.values())
            System.out.println(c + " x 2 = " + c.worth(2));
        System.out.println(Coin.FIVE instanceof Enum);
    }
}
