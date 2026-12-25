import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import java.util.*;

class DoorBell {                            // a source, made by hand
    private final List<ActionListener> list = new ArrayList<>();

    void addActionListener(ActionListener l) {
        list.add(l);
    }

    void press() {
        ActionEvent e = new ActionEvent(this, ActionEvent.ACTION_PERFORMED, "ding");
        for (ActionListener l : list)
            l.actionPerformed(e);           // tell everybody
    }
}

class Grandma implements ActionListener {
    public void actionPerformed(ActionEvent e) {
        System.out.println("I heard " + e.getActionCommand());
    }
}

public class Bell {
    public static void main(String[] args) {
        DoorBell b = new DoorBell();
        b.press();                          // nobody is listening yet
        b.addActionListener(new Grandma());
        b.addActionListener(e -> System.out.println("the dog barks"));
        b.press();
    }
}
