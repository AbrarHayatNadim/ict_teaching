import java.awt.*;

public class Fonts extends Frame {
    Fonts() {
        super("Fonts and measuring");
        setSize(380, 230);
        setVisible(true);
    }

    private void middle(Graphics g, String s, int y) {
        FontMetrics m = g.getFontMetrics();
        int x = (getWidth() - m.stringWidth(s)) / 2;
        g.drawString(s, x, y);
        g.drawLine(x, y + 3, x + m.stringWidth(s), y + 3);
    }

    @Override
    public void paint(Graphics g) {
        g.setFont(new Font("Serif", Font.BOLD, 34));
        middle(g, "Eid Mubarak", 80);
        g.setFont(new Font("SansSerif", Font.ITALIC, 20));
        middle(g, "come and eat with us", 125);
        g.setFont(new Font("Monospaced", Font.PLAIN, 14));
        FontMetrics m = g.getFontMetrics();
        middle(g, "one line is " + m.getHeight() + " pixels high", 170);
    }

    public static void main(String[] args) {
        new Fonts();
    }
}
