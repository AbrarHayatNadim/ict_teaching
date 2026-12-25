import java.io.*;
import javax.servlet.annotation.WebServlet;
import javax.servlet.http.*;

@WebServlet("/basket")
public class Basket extends HttpServlet {
    private static final long serialVersionUID = 1;

    @Override
    protected void doGet(HttpServletRequest q, HttpServletResponse r) throws IOException {
        HttpSession s = q.getSession();                 // the drawer
        Integer n = (Integer) s.getAttribute("teas");
        n = n == null ? 1 : n + 1;
        s.setAttribute("teas", n);

        String language = "unknown";
        if (q.getCookies() != null)
            for (Cookie c : q.getCookies())
                if (c.getName().equals("language"))
                    language = c.getValue();
        Cookie note = new Cookie("language", "bn");     // our own note
        note.setMaxAge(60 * 60 * 24);                   // for one day
        note.setHttpOnly(true);
        r.addCookie(note);
        r.getWriter().println((s.isNew() ? "new guest" : "known guest")
            + ", teas: " + n + ", language: " + language);
    }
}
