public class Stone {
    public static void main(String[] args) {
        String s = "cha";
        s.toUpperCase();                    // the result is thrown away
        System.out.println(s);
        s = s.toUpperCase();                // now s means the new text
        System.out.println(s + " has " + s.length());

        char[] letters = {'r', 'i', 'c', 'e'};
        String a = new String(letters);
        String b = new String(letters, 1, 3);   // from 1, three of them
        System.out.println(a + " " + b);

        System.out.println("four: " + 2 + 2);   // careful!
        System.out.println("four: " + (2 + 2));
    }
}
