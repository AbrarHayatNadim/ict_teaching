import java.awt.*;

public class Controls extends Frame {
    Controls() {
        super("More controls");
        setLayout(new BorderLayout(6, 6));
        TextField name = new TextField("", 20);
        java.awt.List fruit = new java.awt.List(4);
        for (String s : new String[] {"mango", "lychee", "guava", "banana"})
            fruit.add(s);
        Scrollbar volume = new Scrollbar(Scrollbar.HORIZONTAL, 30, 10, 0, 110);
        TextArea out = new TextArea("", 5, 24, TextArea.SCROLLBARS_VERTICAL_ONLY);

        name.addTextListener(e -> out.append("name " + name.getText() + "\n"));
        fruit.addItemListener(e -> out.append(fruit.getSelectedItem() + "\n"));
        volume.addAdjustmentListener(e -> out.append("volume " + e.getValue() + "\n"));

        add(name, BorderLayout.NORTH);
        add(fruit, BorderLayout.WEST);
        add(out, BorderLayout.CENTER);
        add(volume, BorderLayout.SOUTH);
        setSize(340, 220);
        setVisible(true);
    }

    public static void main(String[] args) {
        new Controls();
    }
}
