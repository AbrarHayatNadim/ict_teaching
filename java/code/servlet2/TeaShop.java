import java.io.*;
import javax.servlet.annotation.WebServlet;
import javax.servlet.http.*;

@WebServlet("/tea")
public class TeaShop extends HttpServlet {
    private static final long serialVersionUID = 1;

    private static String safe(String s) {          // no foreign HTML
        return s == null ? "guest" : s.replace("&", "&amp;").replace("<", "&lt;");
    }

    @Override
    protected void doGet(HttpServletRequest q, HttpServletResponse r) throws IOException {
        r.setContentType("text/html; charset=UTF-8");
        r.getWriter().println("<form method=post>"
            + "Name <input name=name> Cups <input name=cups><button>Order</button></form>"
            + "<p>Welcome, " + safe(q.getParameter("name")) + "</p>");
    }

    @Override
    protected void doPost(HttpServletRequest q, HttpServletResponse r) throws IOException {
        r.setContentType("text/plain; charset=UTF-8");
        try {
            int cups = Integer.parseInt(q.getParameter("cups"));
            r.getWriter().println(safe(q.getParameter("name")) + " pays " + cups * 12);
        } catch (NumberFormatException e) {
            r.sendError(HttpServletResponse.SC_BAD_REQUEST);    // 400
        }
    }
}
