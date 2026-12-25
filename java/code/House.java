import java.awt.*;

public class House extends Frame {
    House() {
        super("A house from shapes");
        setSize(340, 260);
        setVisible(true);
    }

    @Override
    public void paint(Graphics g) {
        g.setColor(new Color(243, 210, 150));
        g.fillRect(90, 130, 130, 90);
        g.setColor(new Color(176, 65, 62));
        g.fillPolygon(new int[] {75, 155, 235}, new int[] {130, 70, 130}, 3);
        g.setColor(new Color(110, 70, 40));
        g.fillRoundRect(140, 165, 30, 55, 10, 10);
        g.setColor(Color.ORANGE);
        g.fillOval(260, 50, 45, 45);
        g.setColor(Color.DARK_GRAY);
        g.drawRect(105, 145, 22, 22);
        g.drawLine(20, 220, 320, 220);
        g.drawArc(20, 180, 60, 80, 0, 180);         // a hill
    }

    public static void main(String[] args) {
        new House();
    }
}
