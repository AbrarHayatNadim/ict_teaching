import java.io.File;
import javax.servlet.annotation.WebServlet;
import javax.servlet.http.*;
import org.apache.catalina.Context;
import org.apache.catalina.startup.Tomcat;

/** Starts a small Tomcat with the servlets named on the command line (used by record.py for chapter 35). */
public class Tom {
    public static void main(String[] args) throws Exception {
        Tomcat t = new Tomcat();
        t.setBaseDir(System.getProperty("java.io.tmpdir") + "/_tom");
        t.setPort(8080);
        t.getConnector();
        Context c = t.addContext("", new File(".").getAbsolutePath());
        for (String a : args) {
            Class<?> k = Class.forName(a);
            Tomcat.addServlet(c, a, a);
            for (String path : k.getAnnotation(WebServlet.class).value()) c.addServletMappingDecoded(path, a);
        }
        Tomcat.addServlet(c, "_stop", new HttpServlet() {
            protected void doGet(HttpServletRequest q, HttpServletResponse r) {
                new Thread(() -> { try { Thread.sleep(200); t.stop(); t.destroy(); } catch (Exception e) { } System.exit(0); }).start();
            }
        });
        c.addServletMappingDecoded("/_stop", "_stop");
        t.start();
        t.getServer().await();
    }
}
