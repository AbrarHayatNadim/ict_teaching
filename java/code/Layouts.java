import java.awt.*;

public class Layouts extends Frame {
    private static Panel panel(LayoutManager m, Color c) {
        Panel p = new Panel(m);
        p.setBackground(c);
        return p;
    }

    Layouts() {
        super("Four layout managers");
        setLayout(new GridLayout(2, 2, 10, 10));

        Panel flow = panel(new FlowLayout(), new Color(255, 236, 179));
        for (String s : "one two three four five".split(" "))
            flow.add(new Button(s));

        Panel border = panel(new BorderLayout(), new Color(200, 230, 201));
        border.add(new Button("North"), BorderLayout.NORTH);
        border.add(new Button("South"), BorderLayout.SOUTH);
        border.add(new Button("West"), BorderLayout.WEST);
        border.add(new Button("East"), BorderLayout.EAST);
        border.add(new Button("Center"), BorderLayout.CENTER);

        Panel grid = panel(new GridLayout(3, 3), new Color(187, 222, 251));
        for (int i = 1; i <= 9; i++)
            grid.add(new Button("" + i));

        Panel bag = panel(new GridBagLayout(), new Color(248, 187, 208));
        GridBagConstraints g = new GridBagConstraints();
        g.fill = GridBagConstraints.BOTH;
        g.weightx = g.weighty = 1;
        g.gridwidth = GridBagConstraints.REMAINDER;     // the whole row
        bag.add(new Button("wide"), g);
        g.gridwidth = 1;
        bag.add(new Button("a"), g);
        g.weightx = 3;
        bag.add(new Button("three times b"), g);

        add(flow);
        add(border);
        add(grid);
        add(bag);
        setSize(460, 330);
        setVisible(true);
    }

    public static void main(String[] args) {
        new Layouts();
    }
}
