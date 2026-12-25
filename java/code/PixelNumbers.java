import java.awt.*;
import java.awt.image.*;

public class PixelNumbers extends Frame {
    private final Image img;

    PixelNumbers() throws InterruptedException {
        super("A picture from numbers");
        int w = 200, h = 120;
        int[] pix = new int[w * h];
        for (int y = 0; y < h; y++)
            for (int x = 0; x < w; x++) {
                int red = x * 255 / w, blue = y * 255 / h;
                int green = (x ^ y) & 0xFF;
                pix[y * w + x] = 0xFF000000 | red << 16 | green << 8 | blue;
            }
        img = createImage(new MemoryImageSource(w, h, pix, 0, w));

        int[] back = new int[1];                    // read one point again
        new PixelGrabber(img, 199, 0, 1, 1, back, 0, 1).grabPixels();
        System.out.println("point 199,0: red " + (back[0] >> 16 & 0xFF));
        setSize(260, 190);
        setVisible(true);
    }

    @Override
    public void paint(Graphics g) {
        g.drawImage(img, 30, 45, this);
    }

    public static void main(String[] args) throws InterruptedException {
        new PixelNumbers();
    }
}
