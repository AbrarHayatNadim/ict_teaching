import javax.swing.*;

public class ModelView {
    public static void main(String[] args) {
        // a model can live without any window
        BoundedRangeModel model = new DefaultBoundedRangeModel(7, 0, 0, 10);
        model.addChangeListener(e ->
            System.out.println("view shows " + model.getValue()));

        model.setValue(8);
        model.setValue(99);                 // the model knows its limits
        System.out.println("model holds " + model.getValue());

        ButtonModel b = new DefaultButtonModel();
        b.addActionListener(e -> System.out.println("pressed"));
        b.setArmed(true);
        b.setPressed(true);
        b.setPressed(false);                // down and up again: a click
        System.out.println(UIManager.getCrossPlatformLookAndFeelClassName());
    }
}
