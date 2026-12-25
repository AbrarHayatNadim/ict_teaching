import java.awt.*;
import java.awt.event.*;

public class EventKinds extends Frame {
    private final TextArea log = new TextArea(7, 40);

    EventKinds() {
        super("Which events?");
        setLayout(new FlowLayout());
        Button b = new Button("Button");
        Checkbox c = new Checkbox("Sugar");
        TextField t = new TextField(8);
        add(b);
        add(c);
        add(t);
        add(log);

        b.addActionListener(e -> say("ActionEvent: " + e.getActionCommand()));
        c.addItemListener(e -> say("ItemEvent: " + e.getItem()
            + " " + (e.getStateChange() == ItemEvent.SELECTED)));
        t.addFocusListener(new FocusAdapter() {
            @Override
            public void focusGained(FocusEvent e) {
                say("FocusEvent: text field");
            }
        });
        t.addTextListener(e -> say("TextEvent: " + t.getText()));
        addWindowListener(new WindowAdapter() {
            @Override
            public void windowClosing(WindowEvent e) {
                System.exit(0);
            }
        });
        setSize(360, 220);
        setVisible(true);
    }

    private void say(String s) {
        log.append(s + "\n");
    }

    public static void main(String[] args) {
        new EventKinds();
    }
}
