import java.awt.*;
import java.awt.image.BufferedImage;
import javax.swing.*;

public class Greeting {
    private static Icon heart() {
        BufferedImage b = new BufferedImage(40, 40, BufferedImage.TYPE_INT_ARGB);
        Graphics g = b.getGraphics();
        g.setColor(new Color(192, 57, 43));
        g.fillOval(2, 4, 20, 20);
        g.fillOval(18, 4, 20, 20);
        g.fillPolygon(new int[] {4, 20, 36}, new int[] {19, 38, 19}, 3);
        return new ImageIcon(b);
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> {
            JFrame f = new JFrame("Greeting");
            f.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
            f.setLayout(new FlowLayout());
            JTextField name = new JTextField(14);
            JLabel answer = new JLabel("type a name", heart(), JLabel.CENTER);
            name.addActionListener(e ->             // Enter was pressed
                answer.setText("Hello, " + name.getText() + "!"));
            f.add(name);
            f.add(answer);
            f.setSize(340, 120);
            f.setVisible(true);
        });
    }
}
