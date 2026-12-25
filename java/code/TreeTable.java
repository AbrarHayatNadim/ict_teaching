import java.awt.*;
import javax.swing.*;
import javax.swing.tree.DefaultMutableTreeNode;

public class TreeTable {
    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> {
            JFrame f = new JFrame("Tree and table");
            f.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
            f.setLayout(new GridLayout(1, 2, 6, 0));

            DefaultMutableTreeNode house = new DefaultMutableTreeNode("house");
            DefaultMutableTreeNode kitchen = new DefaultMutableTreeNode("kitchen");
            kitchen.add(new DefaultMutableTreeNode("pot"));
            kitchen.add(new DefaultMutableTreeNode("stove"));
            DefaultMutableTreeNode bedroom = new DefaultMutableTreeNode("bedroom");
            bedroom.add(new DefaultMutableTreeNode("bed"));
            house.add(kitchen);
            house.add(bedroom);
            JTree tree = new JTree(house);

            Object[][] rows = {{"rice", 60, "kg"}, {"oil", 180, "liter"},
                {"egg", 12, "piece"}, {"salt", 40, "kg"}};
            JTable table = new JTable(rows, new String[] {"What", "Taka", "Per"});

            f.add(new JScrollPane(tree));
            f.add(new JScrollPane(table));
            f.setSize(460, 200);
            f.setVisible(true);
        });
    }
}
