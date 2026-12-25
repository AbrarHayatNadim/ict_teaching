"""Write a chapter's README, mark its hub card Ready and update the repo index row.
usage: python3 tools/meta.py src/ssc2.py "<one-line card summary>" """
import re, runpy, sys
REPO = "/home/claude/ict_teaching"; SITE = "/home/claude/abrarhayatnadim.github.io/teaching"
ch = runpy.run_path(sys.argv[1])["CH"]; summary = sys.argv[2]
lv = ch["level"]; n = ch["num"]; t = ch["topics"]
url = f"https://abrarhayatnadim.github.io/teaching/{ch['slug']}/"
book = "SSC ICT textbook (Classes 9-10)" if lv == "SSC" else "HSC ICT textbook (Classes 11-12)"
rows = [("videos.md", f"Scripts of the {len(t)} topic videos, with the stop-and-answer questions"),
        ("notes.md", "Each topic in simple words, then the notes: " + ", ".join(re.sub('<[^>]+>', '', x['title']) for x in t)),
        ("examples.md", f"{len(ch['examples'])} solved examples"),
        ("questions.md", f"{len(ch['mcq'])} MCQs with answers" + (f", {len(ch['short'])} short questions with answers" if ch.get('short') else "") + f", {len(ch['creative'])} creative questions with full solutions"),
        ("faq.md", "Questions students often ask")] + ch.get("repo_files", [])
md = f"# {lv} Chapter {n}: {ch['title']}\n\nWeb page with the interactive videos, demos and quizzes: {url}\n\n| File | What is inside |\n|---|---|\n"
md += "".join(f"| [{f}]({f}) | {d} |\n" for f, d in rows)
md += f"\nTopics follow the NCTB {book}, pages {ch['pages'].replace('&ndash;', '-')}. All explanations, examples and questions are original.\n"
open(f"{REPO}/{ch['repo']}/README.md", "w").write(md)
p = f"{REPO}/README.md"; s = open(p).read()
s = re.sub(rf"\| {lv} {n} \|([^|]*)\|[^\n]*", lambda m: f"| {lv} {n} |{m.group(1)}| Done: [web page]({url}) |", s, count=1)
open(p, "w").write(s)
p = f"{SITE}/index.html"; s = open(p).read()
cid = f"{lv.lower()}-{n}"
m = re.search(rf'<div class="card project-card" id="{cid}">.*?</div>', s, re.S)
title = re.search(r"<h3>(.*?) <span", m.group(0)).group(1)
new = f'''<div class="card project-card" id="{cid}">
          <h3>{title} <span class="badge">Ready</span></h3>
          <p>{summary}</p>
          <div class="btns"><a class="btn" href="{ch['slug']}/">Open chapter</a><a class="btn ghost" href="https://github.com/AbrarHayatNadim/ict_teaching/tree/main/{ch['repo']}">Files</a></div>
        </div>'''
s = s.replace(m.group(0), new, 1); open(p, "w").write(s)
print("meta done:", cid)
