import java.awt.*;
import java.awt.event.*;

public class FirstFrame extends Frame {
    private int clicks = 0;

    FirstFrame() {
        super("My first window");
        setBackground(new Color(255, 248, 225));
        setForeground(Color.BLUE);
        addMouseListener(new MouseAdapter() {
            @Override
            public void mousePressed(MouseEvent e) {
                clicks++;
                repaint();                  // please draw again
            }
        });
        addWindowListener(new WindowAdapter() {
            @Override
            public void windowClosing(WindowEvent e) {
                System.exit(0);             // the X works
            }
        });
        setSize(320, 200);
        setVisible(true);
    }

    @Override
    public void paint(Graphics g) {
        g.drawString("Hello, Grandma!", 40, 90);
        g.drawString("clicks: " + clicks, 40, 120);
    }

    public static void main(String[] args) {
        new FirstFrame();
    }
}
