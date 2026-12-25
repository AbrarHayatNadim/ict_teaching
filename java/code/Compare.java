public class Compare {
    public static void main(String[] args) {
        String a = "Asma", b = "asma";
        System.out.println(a.charAt(0) + " " + a.charAt(a.length() - 1));
        System.out.println(a.equals(b));
        System.out.println(a.equalsIgnoreCase(b));
        System.out.println(a.compareTo("Rina") < 0);

        String file = "wedding.jpg";
        System.out.println(file.endsWith(".jpg") && !file.startsWith("."));
        System.out.println(file.regionMatches(0, "wed-day", 0, 3));

        int e = 0;
        for (char c : file.toCharArray())
            if (c == 'e')
                e++;
        System.out.println(e);
    }
}
