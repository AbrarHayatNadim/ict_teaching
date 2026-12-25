import java.awt.*;
import javax.swing.*;

public class Tabs {
    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> {
            JFrame f = new JFrame("Tabs, list and combo box");
            f.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
            JTabbedPane tabs = new JTabbedPane();

            JList<String> fruit = new JList<>(new String[] {"mango", "lychee",
                "guava", "banana", "papaya", "jackfruit", "pineapple"});
            fruit.setSelectionMode(ListSelectionModel.SINGLE_SELECTION);
            JLabel chosen = new JLabel("nothing chosen");
            fruit.addListSelectionListener(e ->
                chosen.setText("chosen: " + fruit.getSelectedValue()));
            JPanel one = new JPanel(new BorderLayout());
            one.add(new JScrollPane(fruit));
            one.add(chosen, BorderLayout.SOUTH);

            JPanel two = new JPanel();
            JComboBox<String> city = new JComboBox<>(
                new String[] {"Dhaka", "Khulna", "Sylhet", "Rajshahi"});
            two.add(new JLabel("City:"));
            two.add(city);

            tabs.addTab("Fruit", one);
            tabs.addTab("City", two);
            f.add(tabs);
            f.setSize(300, 150);
            f.setVisible(true);
        });
    }
}
