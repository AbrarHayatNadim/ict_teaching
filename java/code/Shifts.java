public class Shifts {
    public static void main(String[] args) {
        int n = 3;
        n = n << 1;                         // 3 -> 6
        n <<= 1;                            // 6 -> 12
        System.out.println(n);
        System.out.println(n >> 2);         // 12 -> 3

        System.out.println(-8 >> 1);        // the minus stays
        System.out.println(-1 >>> 28);      // zeros come in

        int color = 255 << 16 | 136 << 8 | 0;
        System.out.println(Integer.toHexString(color));
        int green = color >> 8 & 255;       // take one part out
        System.out.println(green);
    }
}
