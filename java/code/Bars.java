import java.awt.*;
import javax.swing.*;

public class Bars extends JPanel {
    private final int[] sold = {30, 45, 20, 60, 38};
    private final String[] day = {"Sat", "Sun", "Mon", "Tue", "Wed"};

    Bars() {
        setBorder(BorderFactory.createLineBorder(new Color(46, 125, 80), 6));
        setBackground(Color.WHITE);
        setPreferredSize(new Dimension(360, 210));
    }

    @Override
    protected void paintComponent(Graphics g) {
        super.paintComponent(g);                    // wipe the board
        Insets in = getInsets();                    // how thick is the border?
        int w = (getWidth() - in.left - in.right) / sold.length;
        int floor = getHeight() - in.bottom - 24;
        for (int i = 0; i < sold.length; i++) {
            int x = in.left + i * w + 12, h = sold[i] * 2;
            g.setColor(new Color(31, 94, 140));
            g.fillRect(x, floor - h, w - 24, h);
            g.setColor(Color.BLACK);
            g.drawString(day[i], x + 6, floor + 16);
            g.drawString("" + sold[i], x + 10, floor - h - 5);
        }
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> {
            JFrame f = new JFrame("Bread sold");
            f.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
            f.add(new Bars());
            f.pack();                               // as big as needed
            f.setVisible(true);
        });
    }
}
