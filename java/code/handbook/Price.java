/**
 * Calculates prices of the tea stall.
 *
 * @author Tea Stall Team
 * @version 1.0
 * @see java.math.BigDecimal
 */
public class Price {
    /** The price of one cup, in taka: {@value}. */
    public static final int CUP = 12;

    /** Nobody needs to build one. */
    private Price() { }

    /**
     * Works out what the guest has to pay.
     * With ten cups or more, one cup is {@code free}.
     *
     * @param cups how many cups, at least 0
     * @return the sum in taka
     * @throws IllegalArgumentException if cups is negative
     * @since 1.0
     */
    public static int of(int cups) {
        if (cups < 0)
            throw new IllegalArgumentException("cups " + cups);
        return (cups >= 10 ? cups - 1 : cups) * CUP;
    }
}
