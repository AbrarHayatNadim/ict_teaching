import java.awt.event.*;
import javax.swing.*;

public class SwingMenu {
    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> {
            JFrame f = new JFrame("Menus");
            f.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
            JLabel show = new JLabel("nothing yet", JLabel.CENTER);
            JMenuBar bar = new JMenuBar();
            JMenu file = new JMenu("File");
            file.setMnemonic(KeyEvent.VK_F);            // Alt+F

            JMenuItem save = new JMenuItem("Save");
            save.setAccelerator(KeyStroke.getKeyStroke(
                KeyEvent.VK_S, InputEvent.CTRL_DOWN_MASK));
            save.setToolTipText("Writes everything to the disk");
            save.addActionListener(e -> show.setText("saved!"));
            file.add(new JMenuItem("New"));
            file.add(save);
            file.addSeparator();
            file.add(new JCheckBoxMenuItem("Big letters", true));

            JMenu color = new JMenu("Color");           // a menu in a menu
            ButtonGroup g = new ButtonGroup();
            for (String s : new String[] {"red", "green"}) {
                JRadioButtonMenuItem r = new JRadioButtonMenuItem(s, s.equals("red"));
                g.add(r);
                color.add(r);
            }
            file.add(color);

            bar.add(file);
            f.setJMenuBar(bar);
            f.add(show);
            f.setSize(320, 200);
            f.setVisible(true);
        });
    }
}
