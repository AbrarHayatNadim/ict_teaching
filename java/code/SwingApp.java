import java.awt.FlowLayout;
import javax.swing.*;

public class SwingApp {
    private int count = 0;

    SwingApp() {
        JFrame f = new JFrame("A Swing window");
        f.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        f.setLayout(new FlowLayout());

        JButton plus = new JButton("+ 1"), minus = new JButton("- 1");
        JLabel show = new JLabel("count: 0");
        plus.addActionListener(e -> show.setText("count: " + ++count));
        minus.addActionListener(e -> show.setText("count: " + --count));
        f.add(plus);
        f.add(minus);
        f.add(show);

        f.setSize(320, 110);
        f.setVisible(true);
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(SwingApp::new);      // on the event thread
    }
}
