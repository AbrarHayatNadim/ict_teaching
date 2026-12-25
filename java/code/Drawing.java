import java.awt.*;
import java.awt.event.*;
import java.util.*;
import java.util.List;

public class Drawing extends Frame {
    private final List<int[]> lines = new ArrayList<>();
    private int x, y;
    private String typed = "";

    Drawing() {
        super("Draw with the mouse");
        addMouseListener(new MouseAdapter() {
            @Override
            public void mousePressed(MouseEvent e) {
                x = e.getX();                       // here it begins
                y = e.getY();
            }
        });
        addMouseMotionListener(new MouseMotionAdapter() {
            @Override
            public void mouseDragged(MouseEvent e) {
                lines.add(new int[] {x, y, e.getX(), e.getY()});
                x = e.getX();
                y = e.getY();
                repaint();
            }
        });
        addKeyListener(new KeyAdapter() {
            @Override
            public void keyTyped(KeyEvent e) {
                typed += e.getKeyChar();
                repaint();
            }
        });
        setSize(320, 230);
        setVisible(true);
    }

    @Override
    public void paint(Graphics g) {
        for (int[] l : lines)
            g.drawLine(l[0], l[1], l[2], l[3]);
        g.drawString("typed: " + typed, 20, 210);
    }

    public static void main(String[] args) {
        new Drawing();
    }
}
