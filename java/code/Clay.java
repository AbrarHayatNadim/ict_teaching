public class Clay {
    public static void main(String[] args) {
        StringBuilder s = new StringBuilder("cha");
        s.append(" & ").append("biscuit");      // can be chained
        s.insert(0, "hot ");
        System.out.println(s);

        s.delete(0, 4);
        s.setCharAt(0, 'C');
        s.replace(4, 5, "and");
        System.out.println(s + " " + s.length());

        StringBuilder w = new StringBuilder("madam");
        boolean same = w.reverse().toString().equals("madam");
        System.out.println("same backwards: " + same);
        System.out.println(new StringBuffer(50).capacity());
    }
}
