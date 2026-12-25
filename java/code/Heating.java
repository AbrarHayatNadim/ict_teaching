import java.beans.*;
import java.io.*;

public class Heating {
    private int degrees = 24;
    private final PropertyChangeSupport told = new PropertyChangeSupport(this);
    private final VetoableChangeSupport asked = new VetoableChangeSupport(this);

    public int getDegrees() {
        return degrees;
    }

    public void setDegrees(int d) throws PropertyVetoException {
        asked.fireVetoableChange("degrees", degrees, d);    // may say no
        int old = degrees;
        degrees = d;
        told.firePropertyChange("degrees", old, d);         // tell everybody
    }

    public static void main(String[] args) throws Exception {
        Heating h = new Heating();
        h.told.addPropertyChangeListener(e ->
            System.out.println(e.getOldValue() + " became " + e.getNewValue()));
        h.asked.addVetoableChangeListener(e -> {
            if ((Integer) e.getNewValue() > 30)
                throw new PropertyVetoException("too hot", e);
        });
        h.setDegrees(26);
        try {
            h.setDegrees(90);
        } catch (PropertyVetoException e) {
            System.out.println("veto: " + e.getMessage());
        }

        ByteArrayOutputStream box = new ByteArrayOutputStream();
        try (XMLEncoder x = new XMLEncoder(box)) {          // save the bean
            x.writeObject(h);
        }
        try (XMLDecoder x = new XMLDecoder(new ByteArrayInputStream(box.toByteArray()))) {
            System.out.println("back again: " + ((Heating) x.readObject()).getDegrees());
        }
    }
}
