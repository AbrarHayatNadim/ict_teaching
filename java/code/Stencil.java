import java.util.regex.*;

public class Stencil {
    public static void main(String[] args) {
        System.out.println("01712345678".matches("01\\d{9}"));
        System.out.println("0171-hello".matches("01\\d{9}"));

        Pattern p = Pattern.compile("(\\w+)=(\\d+)");       // two groups
        Matcher m = p.matcher("oil=180, rice=60, tea=?");
        while (m.find())
            System.out.println(m.group(1) + " costs " + m.group(2));

        System.out.println("tea,  oil ;rice".split("\\s*[,;]\\s*").length);
        System.out.println("call 01712345678".replaceAll("\\d(?=\\d{3})", "*"));
        System.out.println(Pattern.compile("TEA", Pattern.CASE_INSENSITIVE)
            .matcher("green tea").find());
    }
}
