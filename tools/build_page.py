"""Build a chapter web page from a chapter data file.

usage: python3 tools/build_page.py src/ssc1.py <website>/teaching

The data file defines CH, a dict with: slug, level ("SSC"/"HSC"), num, title, pages, tagline, repo,
topics [ {id, title, simple, video, notes(html)} ], examples [ (question, [steps]) ],
mcq [ (question, [4 options], "a".."d", why) ], creative [ (stem html, [solution steps]) ],
faq [ (question, answer) ], optional demos (html), code (html), extra_js [file names].
"""
import html, os, runpy, sys

LEVEL = {"SSC": ("SSC ICT", "Classes 9&ndash;10", "NCTB SSC ICT textbook (Classes 9&ndash;10)"),
         "HSC": ("HSC ICT", "Classes 11&ndash;12", "NCTB HSC ICT textbook (Classes 11&ndash;12)")}


def build(ch):
    lv, cls, book = LEVEL[ch["level"]]
    t = ch["topics"]
    nav = [("notes", "Lessons")] + ([("demos", "Demos")] if ch.get("demos") else []) + [("examples", "Examples")] + \
          ([("code", "Code")] if ch.get("code") else []) + [("practice", "Questions")], [("faq", "FAQ")]
    nav = nav[0] + nav[1]
    o = []
    w = o.append
    w(f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{lv} Chapter {ch['num']}: {html.escape(ch['title'])} | Abrar Hayat Nadim</title>
  <meta name="description" content="{lv} Chapter {ch['num']} made easy: {html.escape(ch['tagline'])}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../../css/site.css">
  <link rel="stylesheet" href="../assets/teach.css">
</head>
<body class="academic">
  <nav class="nav" id="nav">
    <div class="wrap">
      <a class="brand" href="../">Abrar Hayat Nadim<span>Teaching</span></a>
      <button class="nav-toggle" aria-label="Open menu" onclick="document.getElementById('nav').classList.toggle('open')">Menu</button>
      <ul>
""")
    for a, b in nav:
        w(f'        <li><a href="#{a}">{b}</a></li>\n')
    w(f"""        <li><a href="../">All chapters</a></li>
      </ul>
    </div>
  </nav>

  <header class="hero">
    <div class="wrap">
      <div class="crumbs"><a href="../">Teaching</a> / {lv} / Chapter {ch['num']}</div>
      <h1>{html.escape(ch['title'])}</h1>
      <div class="role">{lv} ({cls}) &middot; Chapter {ch['num']} &middot; follows textbook pages {ch['pages']}</div>
      <p class="tagline">{ch['tagline']} Every topic starts with a short interactive video and an explanation in simple words,
        followed by notes, solved examples, questions with answers and the questions students ask most.</p>
      <ul class="toc">
""")
    w("        " + "".join(f'<li><a href="#{x["id"]}">{x["title"]}</a></li>' for x in t) + "\n")
    w("""      </ul>
    </div>
  </header>

  <section class="block lesson" id="notes">
    <div class="wrap">
      <h2>Lessons: video, simple words and notes</h2>
      <p class="note">Press play on a video, or step through it with the arrows. Each video stops with a question for you. Tick &ldquo;Read aloud&rdquo; to hear it.</p>
""")
    for i, x in enumerate(t, 1):
        w(f'\n      <h3 id="{x["id"]}">{i}. {x["title"]}</h3>\n')
        w(f'      <div class="simple">{x["simple"]}</div>\n')
        if x.get("video"):
            w(f'      <div data-video="{x["video"]}"></div>\n')
        w("      " + x["notes"].strip() + "\n")
    w("    </div>\n  </section>\n")

    if ch.get("demos"):
        w('\n  <section class="block" id="demos">\n    <div class="wrap">\n      <h2>Try it yourself</h2>\n' + ch["demos"] + '\n    </div>\n  </section>\n')

    w('\n  <section class="block" id="examples">\n    <div class="wrap">\n      <h2>Solved examples</h2>\n'
      '      <p class="note">Think about the answer first, then click to see it worked out.</p>\n')
    for i, (q, steps) in enumerate(ch["examples"], 1):
        w(f'      <details class="example"><summary>{i}. {q}</summary><div class="body"><ol class="steps">\n')
        w("".join(f"        <li>{s}</li>\n" for s in steps))
        w("      </ol></div></details>\n")
    w("    </div>\n  </section>\n")

    if ch.get("code"):
        w('\n  <section class="block" id="code">\n    <div class="wrap">\n      <h2>Code</h2>\n' + ch["code"] + '\n    </div>\n  </section>\n')

    w("""
  <section class="block" id="practice">
    <div class="wrap">
      <h2>Questions and answers</h2>
      <div data-quiz>
        <h3>Multiple choice <span class="score"></span></h3>
        <p class="note">Click an answer for instant feedback. <button class="btn ghost" data-reset style="padding:4px 10px">Start again</button></p>
""")
    for i, (q, opts, ans, why) in enumerate(ch["mcq"], 1):
        w(f'        <div class="mcq" data-answer="{ans}"><div class="q">{i}. {q}</div><div class="opts">\n          ')
        w("".join(f'<button data-k="{k}">{k}. {v}</button>' for k, v in zip("abcd", opts)))
        w(f'</div>\n          <div class="why">{why}</div></div>\n')
    w("      </div>\n")
    if ch.get("short"):
        w('\n      <h3 style="margin-top:26px">Short questions</h3>\n')
        for i, (q, a) in enumerate(ch["short"], 1):
            w(f'      <details class="example"><summary>{i}. {q}</summary><div class="body"><p>{a}</p></div></details>\n')
    w('\n      <h3 style="margin-top:26px">Creative questions</h3>\n'
      '      <p class="note">Board format: (a) knowledge, (b) understanding, (c) application, (d) higher-order thinking. Try first, then open the solution.</p>\n')
    for i, (stem, sol) in enumerate(ch["creative"], 1):
        w(f'      <div class="keybox"><b>Question {i}.</b> {stem}</div>\n')
        w(f'      <details class="example"><summary>Solution to question {i}</summary><div class="body"><ol class="steps">\n')
        w("".join(f"        <li>{s}</li>\n" for s in sol))
        w("      </ol></div></details>\n")
    w("    </div>\n  </section>\n")

    w('\n  <section class="block" id="faq">\n    <div class="wrap">\n      <h2>Questions students often ask</h2>\n      <dl class="faq">\n')
    for q, a in ch["faq"]:
        w(f"        <dt>{q}</dt>\n        <dd>{a}</dd>\n")
    w(f"""      </dl>
      <div class="chapnav">
        <a class="btn ghost" href="../">&larr; All chapters</a>
        <a class="btn ghost" href="https://github.com/AbrarHayatNadim/ict_teaching/tree/main/{ch['repo']}">Chapter files on GitHub</a>
      </div>
    </div>
  </section>

  <footer>
    <div class="wrap">
      <span>&copy; 2026 Abrar Hayat Nadim &middot; Topics follow the {book}; all explanations, videos, examples and questions are original.</span>
      <span><a href="../">Teaching</a> &middot; <a href="../../academic/">Academic profile</a></span>
    </div>
  </footer>
  <script src="../assets/teach.js"></script>
  <script src="videos.js"></script>
  <script src="../assets/vplayer.js"></script>
""")
    for js in ch.get("extra_js", []):
        w(f'  <script src="{js}"></script>\n')
    w("</body>\n</html>\n")
    return "".join(o)


if __name__ == "__main__":
    ch = runpy.run_path(sys.argv[1])["CH"]
    out = os.path.join(sys.argv[2], ch["slug"])
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(build(ch))
    print("page:", os.path.join(out, "index.html"), "|", len(ch["topics"]), "topics,", len(ch["examples"]), "examples,",
          len(ch["mcq"]), "MCQs,", len(ch["creative"]), "creative,", len(ch["faq"]), "FAQ")
