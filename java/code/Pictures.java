import java.awt.*;
import java.awt.image.BufferedImage;
import java.io.*;
import javax.imageio.ImageIO;

public class Pictures extends Frame {
    private final BufferedImage stamp;

    Pictures() throws IOException {
        super("One picture, three sizes");
        BufferedImage hidden = new BufferedImage(60, 60, BufferedImage.TYPE_INT_RGB);
        Graphics g = hidden.getGraphics();          // draw behind the curtain
        g.setColor(new Color(0, 106, 78));
        g.fillRect(0, 0, 60, 60);
        g.setColor(new Color(244, 42, 65));
        g.fillOval(12, 12, 36, 36);
        g.dispose();

        File f = new File("stamp.png");
        ImageIO.write(hidden, "png", f);            // save it
        stamp = ImageIO.read(f);                    // and load it again
        System.out.println(stamp.getWidth() + " x " + stamp.getHeight()
            + ", " + f.length() + " bytes");
        setSize(360, 200);
        setVisible(true);
    }

    @Override
    public void paint(Graphics g) {
        g.drawImage(stamp, 20, 60, this);
        g.drawImage(stamp, 100, 60, 120, 120, this);    // bigger
        g.drawImage(stamp, 240, 60, 100, 40, this);     // squeezed
    }

    public static void main(String[] args) throws IOException {
        new Pictures();
    }
}
