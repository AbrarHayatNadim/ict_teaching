import java.awt.*;

public class Colors extends Frame {
    Colors() {
        super("Mixing light");
        setSize(360, 220);
        setVisible(true);
    }

    @Override
    public void paint(Graphics g) {
        Color[] c = {Color.RED, new Color(255, 255, 0), Color.decode("#FF8800"),
            Color.getHSBColor(0.55f, 1, 1)};
        for (int i = 0; i < c.length; i++) {
            g.setColor(c[i]);
            g.fillRect(20 + i * 80, 50, 70, 60);
            g.setColor(Color.BLACK);
            g.drawString(c[i].getRed() + "," + c[i].getGreen() + ","
                + c[i].getBlue(), 20 + i * 80, 128);
        }
        g.setXORMode(Color.WHITE);              // mix with what is there
        g.fillOval(60, 60, 220, 40);
        g.setPaintMode();                       // back to normal
        g.drawString("the oval was drawn in XOR mode", 60, 170);
    }

    public static void main(String[] args) {
        new Colors();
    }
}
