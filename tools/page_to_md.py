"""Export a chapter web page's sections to Markdown files for the repository.

    python tools/page_to_md.py <chapter index.html> <output folder>
"""
import re, sys, os
from bs4 import BeautifulSoup, NavigableString

def inline(el):
    out = []
    for c in el.children:
        if isinstance(c, NavigableString):
            out.append(str(c))
        elif c.name in ("b", "strong"):
            out.append("**" + inline(c).strip() + "**")
        elif c.name in ("i", "em"):
            out.append("*" + inline(c).strip() + "*")
        elif c.name == "code":
            out.append("`" + c.get_text() + "`")
        elif c.name == "sub":
            out.append("_" + c.get_text())
        elif c.name == "sup":
            out.append("^" + c.get_text())
        elif c.name == "a":
            out.append("[" + inline(c).strip() + "](" + c.get("href", "") + ")")
        elif c.name == "br":
            out.append("  \n")
        elif c.name == "button":
            continue
        else:
            out.append(inline(c))
    return re.sub(r"[ \t\n]+", " ", "".join(out)).replace("  \n", "\n")

def block(el, lines):
    for c in el.children:
        if isinstance(c, NavigableString) or c.name is None:
            continue
        cls = c.get("class") or []
        if c.name in ("h2", "h3"):
            lines.append("\n" + ("## " if c.name == "h2" else "### ") + inline(c).strip() + "\n")
        elif c.name == "p":
            t = inline(c).strip()
            if t: lines.append(t + "\n")
        elif c.name in ("ul", "ol"):
            for i, li in enumerate(c.find_all("li", recursive=False), 1):
                lines.append(("%d. " % i if c.name == "ol" else "- ") + inline(li).strip())
            lines.append("")
        elif c.name == "table":
            rows = c.find_all("tr")
            for k, r in enumerate(rows):
                cells = [inline(x).strip() for x in r.find_all(["th", "td"])]
                lines.append("| " + " | ".join(cells) + " |")
                if k == 0: lines.append("|" + "---|" * len(cells))
            lines.append("")
        elif c.name == "details":
            lines.append("**" + inline(c.find("summary")).strip() + "**\n")
            block(c.find(class_="body") or c, lines)
        elif c.name == "pre":
            lines.append("```c\n" + c.get_text().strip() + "\n```\n")
        elif c.name == "dl":
            for dt in c.find_all("dt"):
                lines.append("**" + inline(dt).strip() + "**  \n" + inline(dt.find_next_sibling("dd")).strip() + "\n")
        elif "mcq" in cls:
            q = inline(c.find(class_="q")).strip()
            opts = [inline(b).strip() for b in c.select(".opts button")]
            ans = c.get("data-answer")
            right = next((o for o in opts if o.startswith(ans + ".")), ans)
            lines.append("**" + q + "**  \n" + "  ".join(opts) + "  \nAnswer: " + right + ". " + inline(c.find(class_="why")).strip() + "\n")
        elif "demo" in cls or c.has_attr("data-video"):
            if c.has_attr("data-video"):
                lines.append("*Video: " + c["data-video"] + " (see videos.md, or play it on the web page)*\n")
            continue
        elif "simple" in cls:
            lines.append("> **In simple words:** " + inline(c).strip() + "\n")
        elif "keybox" in cls or "tip" in cls:
            lines.append("> " + inline(c).strip().replace("\n", "\n> ") + "\n")
        else:
            block(c, lines)

def section(soup, sid, title):
    lines = ["# " + title, ""]
    block(soup.find(id=sid).find(class_="wrap"), lines)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip() + "\n"

if __name__ == "__main__":
    src, out = sys.argv[1], sys.argv[2]
    soup = BeautifulSoup(open(src, encoding="utf-8").read(), "html.parser")
    title = soup.find("h1").get_text().strip()
    for sid, fname, label in [("notes", "notes.md", "Notes"), ("examples", "examples.md", "Worked examples"),
                              ("practice", "questions.md", "Practice questions"), ("faq", "faq.md", "Student FAQ")]:
        if soup.find(id=sid):
            open(os.path.join(out, fname), "w", encoding="utf-8").write(section(soup, sid, title + ": " + label))
    print("exported", out)
