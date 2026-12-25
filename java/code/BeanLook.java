import java.beans.*;

public class BeanLook {
    public static class Lamp {                  // a bean
        private String color = "white";
        private boolean on;

        public Lamp() { }
        public String getColor() { return color; }
        public void setColor(String c) { color = c; }
        public boolean isOn() { return on; }
        public void setOn(boolean b) { on = b; }
    }

    public static void main(String[] args) throws Exception {
        BeanInfo info = Introspector.getBeanInfo(Lamp.class, Object.class);
        Lamp lamp = new Lamp();
        for (PropertyDescriptor p : info.getPropertyDescriptors()) {
            System.out.println(p.getName() + ": " + p.getPropertyType().getSimpleName()
                + " = " + p.getReadMethod().invoke(lamp));
            if (p.getName().equals("color"))
                p.getWriteMethod().invoke(lamp, "red");
        }
        System.out.println(lamp.getColor());
    }
}
