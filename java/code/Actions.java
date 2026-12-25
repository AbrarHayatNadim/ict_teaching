import java.awt.*;
import java.awt.event.*;
import javax.swing.*;

public class Actions {
    static class Paint extends AbstractAction {
        private static final long serialVersionUID = 1;
        private final transient JPanel p;
        private final Color c;

        Paint(String name, Color c, JPanel p) {
            super(name);
            this.p = p;
            this.c = c;
            putValue(SHORT_DESCRIPTION, "paint it " + name);
        }
        public void actionPerformed(ActionEvent e) {
            p.setBackground(c);
            setEnabled(false);              // grey in all places at once
        }
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> {
            JFrame f = new JFrame("Toolbar and popup");
            f.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
            JPanel wall = new JPanel();
            Action green = new Paint("Green", new Color(165, 214, 167), wall);
            Action yellow = new Paint("Yellow", new Color(255, 236, 160), wall);

            JToolBar bar = new JToolBar();
            JPopupMenu pop = new JPopupMenu();
            for (Action a : new Action[] {green, yellow}) {
                bar.add(a);                 // the same action...
                pop.add(a);                 // ...in two places
            }
            wall.setComponentPopupMenu(pop);
            f.add(bar, BorderLayout.NORTH);
            f.add(wall);
            f.setSize(330, 200);
            f.setVisible(true);
        });
    }
}
