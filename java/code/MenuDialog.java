import java.awt.*;

public class MenuDialog extends Frame {
    MenuDialog() {
        super("Menu and dialog");
        MenuBar bar = new MenuBar();
        Menu file = new Menu("File");
        MenuItem fresh = new MenuItem("New", new MenuShortcut('N'));
        MenuItem quit = new MenuItem("Quit...");
        file.add(fresh);
        file.add(quit);
        file.addSeparator();
        file.add(new CheckboxMenuItem("Big letters", true));
        bar.add(file);
        setMenuBar(bar);

        quit.addActionListener(e -> ask());
        setSize(320, 200);
        setVisible(true);
    }

    private void ask() {
        Dialog d = new Dialog(this, "Question", true);      // true: modal
        d.setLayout(new FlowLayout());
        d.add(new Label("Really quit?"));
        Button yes = new Button("Yes"), no = new Button("No");
        yes.addActionListener(e -> System.exit(0));
        no.addActionListener(e -> d.dispose());
        d.add(yes);
        d.add(no);
        d.setSize(230, 90);
        d.setLocationRelativeTo(this);
        d.setVisible(true);
    }

    public static void main(String[] args) {
        new MenuDialog();
    }
}
