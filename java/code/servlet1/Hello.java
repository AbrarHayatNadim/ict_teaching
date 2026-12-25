import java.io.*;
import javax.servlet.*;
import javax.servlet.annotation.WebServlet;

@WebServlet("/hello")                       // for this address
public class Hello extends GenericServlet {
    private static final long serialVersionUID = 1;
    private int visitors = 0;

    @Override
    public void init() {
        System.out.println("(server) init");
    }

    @Override
    public void service(ServletRequest q, ServletResponse r) throws IOException {
        r.setContentType("text/html; charset=UTF-8");
        PrintWriter out = r.getWriter();
        int n;
        synchronized (this) {               // many visitors at once
            n = ++visitors;
        }
        out.println("<h1>Hello, visitor " + n + "</h1>");
        out.println("<p>Tea is ready.</p>");
    }

    @Override
    public void destroy() {
        System.out.println("(server) destroy");
    }
}
