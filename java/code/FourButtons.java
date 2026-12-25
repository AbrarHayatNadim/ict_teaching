import java.awt.*;
import javax.swing.*;

public class FourButtons {
    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> {
            JFrame f = new JFrame("Four kinds of buttons");
            f.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
            f.setLayout(new FlowLayout(FlowLayout.LEFT, 10, 8));
            JTextArea log = new JTextArea(5, 28);

            JButton b = new JButton("Ring");
            b.addActionListener(e -> log.append("ding!\n"));
            JToggleButton t = new JToggleButton("Quiet");
            t.addItemListener(e -> log.append("quiet: " + t.isSelected() + "\n"));
            JCheckBox c = new JCheckBox("Sugar");
            c.addItemListener(e -> log.append("sugar: " + c.isSelected() + "\n"));
            f.add(b);
            f.add(t);
            f.add(c);

            ButtonGroup g = new ButtonGroup();      // only one of them
            for (String s : new String[] {"tea", "coffee", "milk"}) {
                JRadioButton r = new JRadioButton(s);
                r.addActionListener(e -> log.append("drink: " + e.getActionCommand() + "\n"));
                g.add(r);
                f.add(r);
            }
            f.add(new JScrollPane(log));
            f.setSize(350, 210);
            f.setVisible(true);
        });
    }
}
