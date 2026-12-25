import java.awt.*;
import java.awt.event.*;

public class TeaOrder extends Frame {
    TeaOrder() {
        super("Tea order");
        setLayout(new GridLayout(4, 2, 8, 6));
        Checkbox sugar = new Checkbox("sugar"), milk = new Checkbox("milk", true);
        CheckboxGroup size = new CheckboxGroup();
        Checkbox small = new Checkbox("small", size, true);
        Checkbox large = new Checkbox("large", size, false);
        Label answer = new Label("...");
        Button order = new Button("Order");

        order.addActionListener(e -> answer.setText(
            size.getSelectedCheckbox().getLabel() + " tea"
            + (sugar.getState() ? " + sugar" : "")
            + (milk.getState() ? " + milk" : "")));

        add(new Label("With:"));
        add(new Label("Size:"));
        add(sugar);
        add(small);
        add(milk);
        add(large);
        add(answer);
        add(order);
        setSize(300, 170);
        setVisible(true);
    }

    public static void main(String[] args) {
        new TeaOrder();
    }
}
