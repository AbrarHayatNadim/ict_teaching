public class Cutting {
    public static void main(String[] args) {
        String mail = "  rina@school.bd ";
        mail = mail.strip();                    // spaces away
        int at = mail.indexOf('@');
        String name = mail.substring(0, at);    // before place at
        String server = mail.substring(at + 1);
        System.out.println(name + " | " + server);

        System.out.println(mail.indexOf("xyz"));    // not there
        System.out.println(mail.lastIndexOf('.'));
        System.out.println(server.replace('o', '0'));
        System.out.println(mail.contains("school"));
    }
}
