import java.awt.*;
import java.awt.image.*;

public class Filters extends Frame {
    static class Gray extends RGBImageFilter {
        @Override
        public int filterRGB(int x, int y, int c) {
            int g = (int) ((c >> 16 & 255) * .30 + (c >> 8 & 255) * .59
                + (c & 255) * .11);
            return c & 0xFF000000 | g << 16 | g << 8 | g;
        }
    }

    private final Image color, gray, piece;

    Filters() {
        super("Original, grey, cut out");
        BufferedImage b = new BufferedImage(110, 110, BufferedImage.TYPE_INT_ARGB);
        Graphics g = b.getGraphics();
        g.setColor(new Color(135, 206, 235));
        g.fillRect(0, 0, 110, 110);
        g.setColor(new Color(250, 190, 40));
        g.fillOval(65, 8, 34, 34);
        g.setColor(new Color(46, 125, 80));
        g.fillOval(-20, 60, 160, 100);
        g.setColor(new Color(192, 57, 43));
        g.fillRect(30, 50, 34, 34);
        color = b;
        gray = createImage(new FilteredImageSource(b.getSource(), new Gray()));
        piece = createImage(new FilteredImageSource(b.getSource(),
            new CropImageFilter(25, 45, 45, 45)));
        setSize(380, 190);
        setVisible(true);
    }

    @Override
    public void paint(Graphics g) {
        g.drawImage(color, 20, 50, this);
        g.drawImage(gray, 145, 50, this);
        g.drawImage(piece, 270, 50, 90, 90, this);
    }

    public static void main(String[] args) {
        new Filters();
    }
}
