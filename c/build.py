"""Builds the C course: runs and records every program, checks every story, writes the web pages.

python3 c/build.py ../abrarhayatnadim.github.io/teaching/c
"""
import hashlib
import html
import json
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE
# what differs between the C and the Java course (java/build.py changes these)
K = {"dir": "c", "home": "C language", "name": "C", "bn": "সি", "title": "C language, made easy", "title_bn": "সি ভাষা, সহজ করে",
     "note": 'The lesson order follows the sections of <i>The C Programming Language</i>, 2nd edition, by Brian W. Kernighan and Dennis M. Ritchie, so you can read along with your own copy. The explanations, stories and programs here are my own. · <span lang="bn">পাঠের ক্রম কার্নিহান ও রিচির বই অনুযায়ী। ব্যাখ্যা, গল্প আর প্রোগ্রামগুলো আমার নিজের।</span>'}
PARTS = {}
REPO = "https://github.com/AbrarHayatNadim/ict_teaching"
CACHE = Path("/tmp/c_recordings")
ICONS = set(re.findall(r"(?:^|[\s,{])(\w+): function", (HERE / "web/icons.js").read_text()))
esc = lambda s: html.escape(s, quote=False)
VALUED = {"tin", "card", "cell", "sign", "tv", "board", "folder", "phone", "laptop"}
problems = []


def inline(s):
    return re.sub(r"`(.+?)`", r"<code>\1</code>", esc(s))


def two(s, where):
    p = [x.strip() for x in s.split("||")]
    if len(p) != 2 or not all(p):
        problems.append(f"{where}: needs English || Bangla: {s[:60]}")
        p = (p + ["", ""])[:2]
    return p


def pair(s):
    a = s.strip().split("|")
    return [a[0].strip(), a[-1].strip()]


def actions(s, where):
    out = []
    for a in re.findall(r'\s*\w+:"[^"]*"|[^,]+', s):
        a = a.strip()
        if not a:
            continue
        if m := re.match(r'(\w+):"(.*)"$', a): out.append(["say", m[1], pair(m[2])])
        elif m := re.match(r"(\w+)->(\w+)$", a): out.append(["link", m[1], m[2]])
        elif m := re.match(r"(\w+)-/(\w+)$", a): out.append(["cut", m[1], m[2]])
        elif m := re.match(r"(\w+)>([1-5][ab])$", a): out.append(["mv", m[1], m[2]])
        elif m := re.match(r"(\w+)=(.*)$", a): out.append(["=", m[1], m[2].replace("\\_", "\0").replace("_", " ").replace("\0", "_")])
        elif m := re.match(r"([+\-*])(\w+)$", a): out.append([m[1], m[2]])
        else: problems.append(f"{where}: cannot read action {a!r}")
    return out


def check_story(S, where):
    at = {i: d["at"] for i, d in S["a"].items()}
    on = {i: not d.get("hide") for i, d in S["a"].items()}
    def look(step, say=None):
        seen = {}
        for i in at:
            if on[i]:
                if at[i] in seen: problems.append(f"{where} step {step}: {i} and {seen[at[i]]} share place {at[i]}")
                seen[at[i]] = i
        if say and not on.get(say): problems.append(f"{where} step {step}: hidden {say} speaks")
        if say and at[say][1] == "b" and at[say][0] + "a" in seen: problems.append(f"{where} step {step}: {say} speaks from under {seen[at[say][0] + 'a']}")
    for n, s in enumerate(S["s"], 1):
        say = None
        for a in s["d"]:
            ids = a[1:3] if a[0] in ("link", "cut") else a[1:2]
            if any(i not in at for i in ids): problems.append(f"{where} step {n}: unknown {a}"); continue
            if a[0] == "mv": at[a[1]] = a[2]; on[a[1]] = True
            elif a[0] == "+": on[a[1]] = True
            elif a[0] == "-": on[a[1]] = False
            elif a[0] == "say": say = a[1]
            elif a[0] == "=" and S["a"][a[1]]["i"] not in VALUED: problems.append(f"{where} step {n}: {a[1]} cannot show a value")
        look(n, say)
    o = S["t"]["o"]
    if not any(x["ok"] for x in o.values()) or all(x["ok"] for x in o.values()): problems.append(f"{where}: needs right and wrong things to tap")
    for i in o:
        if not on.get(i): problems.append(f"{where}: {i} cannot be tapped, it is hidden")


def parse(path):
    lines = path.read_text(encoding="utf-8").split("\n")
    c = {"topics": []}
    m = re.match(r"# (\w+) \| (.+) \| (.+)$", lines[0])
    c["id"], c["en"], c["bn"] = m.groups()
    c["intro"] = two(lines[1], path.name)
    t = None
    for n, l in enumerate(lines[2:], 3):
        l = l.rstrip()
        if not l:
            continue
        w = f"{path.name}:{n}"
        if l.startswith("## "):
            m = re.match(r"## (\S+) (.+) · (.+)$", l)
            t = {"no": m[1], "en": m[2], "bn": m[3], "terms": [], "S": {"a": {}, "s": [], "t": {"q": None, "o": {}}}, "w": w}
            c["topics"].append(t)
        elif m := re.match(r"(EN|BN|TECH|WARN): (.+)$", l):
            t[m[1]] = m[2] if m[1] in ("EN", "BN") else two(m[2], w)
        elif l.startswith("@ "):
            for a in re.split(r";\s+(?=~?\w+ \w+!? )", l[2:]):
                a = a.strip()
                m = re.match(r"(~?)(\w+) (\w+)(!?) ([1-5][ab])(?: =(\S+))?(?: (#[0-9a-f]{6}))?(?: (.+))?$", re.sub(r"^(~?\w+ \w+!?) (#[0-9a-f]{6}) ([1-5][ab](?: =\S+)?)", r"\1 \3 \2", a))
                if not m: problems.append(f"{w}: cannot read {a!r}"); continue
                if m[3] not in ICONS: problems.append(f"{w}: no picture {m[3]}")
                if m[6] and m[3] not in VALUED: problems.append(f"{w}: {m[3]} cannot show a value")
                d = {"i": m[3], "at": m[5]}
                if m[1]: d["hide"] = 1
                if m[4]: d["off"] = 1
                if m[6]: d["v"] = m[6].replace("\\_", "\0").replace("_", " ").replace("\0", "_")
                if m[7]: d["c"] = m[7]
                if m[8]: d["l"] = pair(m[8])
                t["S"]["a"][m[2]] = d
        elif l.startswith("> "):
            p = [x.strip() for x in l[2:].split("||")]
            if len(p) < 2: problems.append(f"{w}: step needs two languages"); continue
            t["S"]["s"].append({"en": p[0], "bn": p[1], "d": actions(p[2], w) if len(p) > 2 else []})
        elif l.startswith("? "):
            t["S"]["t"]["q"] = two(l[2:], w)
        elif m := re.match(r"([!x]) (\w+) (.+)$", l):
            en, bn = two(m[3], w)
            t["S"]["t"]["o"][m[2]] = {"ok": m[1] == "!", "en": en, "bn": bn}
        elif m := re.match(r"CODE(\*?) (\S+)(?: args=(\S+))?(?: jvm=(\S+))?(?: rel=(\S+))?(?: <(.*))?$", l):
            t["code"] = {"file": m[2], "args": (m[3] or "").replace(",", " "), "jvm": (m[4] or "").replace(",", " "), "rel": m[5] or "11", "in": (m[6] or "").replace("\\n", "\n"), "plain": bool(m[1])}
        elif m := re.match(r"(RUN|GUI) (\S+)(?: (.+))?$", l):
            t["code"] = {"file": m[2], "kind": m[1], "acts": m[3] or "", "rel": "11", "plain": True}
        elif l.startswith("SHOT "):
            t.setdefault("shots", []).append(two(l[5:], w))
        elif l.startswith("TERM "):
            p = [x.strip() for x in l[5:].split(" | ")]
            if len(p) != 4: problems.append(f"{w}: term needs 4 parts"); continue
            t["terms"].append([x.replace("\\|", "|") for x in p])
        else:
            problems.append(f"{w}: cannot read line {l[:70]!r}")
    for t in c["topics"]:
        for k in ("EN", "BN", "TECH", "code"):
            if k not in t: problems.append(f"{t['w']} {t['no']}: missing {k}")
        if not t["terms"]: problems.append(f"{t['w']} {t['no']}: no terms")
        if not t["S"]["t"]["q"]: problems.append(f"{t['w']} {t['no']}: no question")
        check_story(t["S"], f"{path.name} {t['no']}")
    return c


def run(code):
    from record import record
    src = ROOT / "code" / code["file"]
    if not src.exists():
        problems.append(f"no program {code['file']}"); return None
    text = src.read_text(encoding="utf-8").rstrip("\n")
    key = hashlib.md5((text + code["args"] + code["in"] + (ROOT / "record.py").read_text()).encode()).hexdigest()
    CACHE.mkdir(exist_ok=True); f = CACHE / (key + ".json")
    if not f.exists():
        f.write_text(json.dumps(record(src, code["in"], code["args"]), ensure_ascii=False), encoding="utf-8")
    r = json.loads(f.read_text(encoding="utf-8"))
    return {"src": text, "in": code["in"], "steps": r["steps"], "end": r["end"], "out": r["out"]}


LANG = """<div class="lang" role="group" aria-label="Language">
        <button type="button" data-l="both" aria-pressed="true">Both · <span lang="bn">দুটোই</span></button>
        <button type="button" data-l="bn" aria-pressed="false" lang="bn">বাংলা</button>
        <button type="button" data-l="en" aria-pressed="false">English</button>
      </div>"""


def both(en, bn, tag="p"):
    return f'<{tag} class="for-bn" lang="bn">{bn}</{tag}><{tag} class="for-en">{en}</{tag}>'


def page(path, depth, title, desc, crumbs, h1, bn, intro, body, chapters, scripts=""):
    up = "../" * depth
    root = up + "../../"
    nav = "".join(f'\n        <li><a href="{up}{u}/">{t}</a></li>' for u, t in ([(c["slug"], c["tab"]) for c in chapters] if len(chapters) < 12 else []) + [("terms", "Terms")])
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(title)} | Abrar Hayat Nadim</title>
  <meta name="description" content="{html.escape(desc)}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;500;600;700&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{root}css/site.css">
  <link rel="stylesheet" href="{up or './'}assets/c.css">
</head>
<body class="academic" data-course="{K["dir"]}">
  <nav class="nav" id="nav">
    <div class="wrap">
      <a class="brand" href="{root}">Abrar Hayat Nadim<span>{K["home"]}</span></a>
      <button class="nav-toggle" aria-label="Open menu" onclick="document.getElementById('nav').classList.toggle('open')">Menu</button>
      <ul>
        <li><a href="{up or './'}">{K["name"]} home</a></li>{nav}
        <li><a href="{root}teaching/">Teaching</a></li>
      </ul>
    </div>
  </nav>
  <header class="hero">
    <div class="wrap">
      <div class="crumbs"><a href="{root}teaching/">Teaching</a> / {crumbs}</div>
      <h1>{esc(h1)}</h1>
      <div class="role for-bn" lang="bn">{bn}</div>
      {both(inline(intro[0]), inline(intro[1]))}
      {LANG}
    </div>
  </header>
{body}
  <footer>
    <div class="wrap">
      <span>&copy; 2026 Abrar Hayat Nadim</span>
      <span><a href="{root}teaching/">Teaching</a> &middot; <a href="{REPO}/tree/main/{K["dir"]}">Files on GitHub</a></span>
    </div>
  </footer>
{scripts}  <script src="{up or './'}assets/c.js"></script>
</body>
</html>
""", encoding="utf-8")


def topic(t):
    ident = "s" + t["no"].replace(".", "-").lower()
    warn = f'<div class="warn"><h4>Common mistake · <span lang="bn">সাধারণ ভুল</span></h4>{both(inline(t["WARN"][0]), inline(t["WARN"][1]))}</div>' if "WARN" in t else ""
    terms = "".join(f'<div><dt>{esc(a)} <span class="for-bn" lang="bn">{b}</span></dt><dd class="for-en">{inline(c)}</dd><dd class="for-bn" lang="bn">{inline(d)}</dd></div>' for a, b, c, d in t["terms"])
    k = t["code"]; r = t["prog"]
    prog = f'<div class="cv" data-kind="prog" data-id="{ident}"></div>'
    if k["plain"]:
        prog = "".join(f'<p class="fn">{esc(n)}</p><pre class="plain">{esc(x)}</pre>' for n, x in r["files"]) if "files" in r else f'<pre class="plain">{esc(r["src"])}</pre>'
        prog += "".join(f'<figure class="shot"><img loading="lazy" width="{r["size"][f][0]}" height="{r["size"][f][1]}" src="../assets/shots/{f}" alt="{html.escape(a[0])}">{both(inline(a[0]), inline(a[1]), "figcaption")}</figure>' for f, a in zip(r.get("shots", []), t.get("shots", [])))
        if r["out"]: prog += f'<pre class="plain res">{esc(r["out"])}</pre>'
    return f"""    <article class="topic" id="{ident}">
      <h2><span class="num">{t['no']}</span> <span class="for-en t-en">{esc(t['en'])}</span> <span class="for-bn t-bn" lang="bn">{t['bn']}</span></h2>
      <div class="cv" data-kind="story" data-id="{ident}"></div>
      <div class="pair">
        <div class="for-bn side" lang="bn"><h3>সহজ কথায়</h3><p>{inline(t['BN'])}</p></div>
        <div class="for-en side"><h3>In simple words</h3><p>{inline(t['EN'])}</p></div>
      </div>
      {prog}
      <p class="file"><a href="{REPO}/{"tree" if "files" in r else "blob"}/main/{K["dir"]}/code/{k['file']}">{k['file']}</a></p>
      <div class="tech"><h4>In real software · <span lang="bn">আসল সফটওয়্যারে</span></h4>{both(inline(t['TECH'][0]), inline(t['TECH'][1]))}</div>
      {warn}
      <h3 class="wh">Words to know · <span lang="bn">যে শব্দগুলো জানতে হবে</span></h3>
      <dl class="terms">{terms}</dl>
    </article>
"""


def main(out):
    chs = [parse(p) for p in sorted((ROOT / "lessons").glob("*.txt"), key=lambda p: (len(p.stem), p.stem))]
    for c in chs:
        c["slug"] = "appendix" if c["id"] == "A" else "ch" + c["id"]
        c["tab"] = "Appendix" if c["id"] == "A" else c["id"]
        for t in c["topics"]:
            if "code" in t: t["prog"] = run(t["code"])
            if t.get("prog") and len(t.get("shots", [])) != len(t["prog"].get("shots", [])): problems.append(f"{t['w']} {t['no']}: {len(t['prog'].get('shots', []))} pictures but {len(t.get('shots', []))} captions")
    if problems:
        print("\n".join(problems)); sys.exit(f"{len(problems)} problems")
    if out.exists():
        shutil.rmtree(out)
    (out / "assets").mkdir(parents=True)
    for f in ("c.css", "c.js", "icons.js", "cvideo.js"):
        shutil.copy(HERE / "web" / f, out / "assets" / f)
    if "after" in K: K["after"](out, chs)
    n = sum(len(c["topics"]) for c in chs)
    words = sorted(((a, b, c1, d, f'{c["slug"]}/#s{t["no"].replace(".", "-").lower()}', t["no"]) for c in chs for t in c["topics"] for a, b, c1, d in t["terms"]), key=lambda x: re.sub(r"^\W+", "", x[0]).lower() or x[0])
    for i, c in enumerate(chs):
        d = out / c["slug"]; d.mkdir()
        data = {"s" + t["no"].replace(".", "-").lower(): {"story": t["S"], **({} if t["code"]["plain"] else {"prog": t["prog"]})} for t in c["topics"]}
        (d / "lessons.js").write_text("window.LESSONS = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
        toc = "".join(f'<li><a href="#s{t["no"].replace(".", "-").lower()}"><b>{t["no"]}</b> <span class="for-en">{esc(t["en"])}</span> <span class="for-bn t-bn" lang="bn">{t["bn"]}</span></a></li>' for t in c["topics"])
        prev = f'<a class="btn ghost" href="../{chs[i-1]["slug"]}/">&larr; {esc(chs[i-1]["en"])}</a>' if i else '<a class="btn ghost" href="../">&larr; ' + K["name"] + ' home</a>'
        nxt = f'<a class="btn" href="../{chs[i+1]["slug"]}/">Next: {esc(chs[i+1]["en"])} &rarr;</a>' if i + 1 < len(chs) else '<a class="btn" href="../terms/">Next: every word, A to Z &rarr;</a>'
        name = "Appendices" if c["id"] == "A" else f"Chapter {c['id']}"
        page(d / "index.html", 1, f"{K['name']} {name}: {c['en']}", f"{K['name']} {name}: {c['en']}, explained in simple English and Bangla with animated stories and recorded program runs.", f'<a href="../">{K["home"]}</a> / {name}', c["en"], c["bn"], c["intro"],
             f'  <main class="wrap">\n    <details class="toc" open><summary>{len(c["topics"])} lessons · <span lang="bn">পাঠ</span></summary><ol>{toc}</ol></details>\n' + "".join(topic(t) for t in c["topics"]) + f'    <div class="btns pager">{prev}{nxt}</div>\n  </main>', chs,
             '  <script src="lessons.js"></script>\n  <script src="../assets/icons.js"></script>\n  <script src="../assets/cvideo.js"></script>\n')
    cards = "".join((f'<h2 class="part">{PARTS[c["id"]]}</h2>' if c["id"] in PARTS else "") + f'<section class="chap"><h2><a href="{c["slug"]}/">{"Appendices" if c["id"] == "A" else c["id"]}. {esc(c["en"])}</a> <span class="for-bn t-bn" lang="bn">{c["bn"]}</span></h2><ol>' + "".join(f'<li data-q="{html.escape((t["en"] + " " + t["bn"] + " " + " ".join(x[0] + " " + x[1] for x in t["terms"])).lower())}"><a href="{c["slug"]}/#s{t["no"].replace(".", "-").lower()}"><b>{t["no"]}</b> <span class="for-en">{esc(t["en"])}</span> <span class="for-bn t-bn" lang="bn">{t["bn"]}</span></a></li>' for t in c["topics"]) + "</ol></section>" for c in chs).replace("Appendices. ", "Appendices: ")
    page(out / "index.html", 0, K["title"], f"Learn {K['name']} in {n} short lessons in English and Bangla: an animated everyday story and a recorded program run for each.", K["home"], K["title"], K["title_bn"],
         (f"{n} short lessons. Each one has an everyday story you can tap, and a real {K['name']} program that runs one line at a time.", f"{str(n).translate(str.maketrans('0123456789', '০১২৩৪৫৬৭৮৯'))}টি ছোট পাঠ। প্রতিটায় একটা ঘরোয়া গল্প, যেটা ছুঁয়ে খেলা যায়, আর একটা আসল {K['bn']} প্রোগ্রাম, যেটা এক লাইন এক লাইন করে চলে।"),
         f"""  <main class="wrap">
    <input type="search" id="q" placeholder="Search a topic or word / খুঁজুন" aria-label="Search the lessons">
    <p id="none" class="note" hidden>Nothing found. · <span lang="bn">পাওয়া যায়নি।</span></p>
    <div class="chaps">{cards}</div>
    <div class="btns pager"><a class="btn" href="{chs[0]['slug']}/">Start with lesson 1.1</a><a class="btn ghost" href="terms/">Every word, A to Z</a></div>
    <p class="note">{K["note"]}</p>
  </main>""", chs)
    rows = "".join(f'<div data-q="{html.escape((a + " " + b).lower())}"><dt>{esc(a)} <span class="for-bn" lang="bn">{b}</span> <a href="../{u}" aria-label="Lesson {no}">{no}</a></dt><dd class="for-en">{inline(c1)}</dd><dd class="for-bn" lang="bn">{inline(d)}</dd></div>' for a, b, c1, d, u, no in words)
    page(out / "terms/index.html", 1, f"Every {K['name']} word, A to Z", f"{len(words)} words of {K['home']} explained in one line each, in English and Bangla.", f'<a href="../">{K["home"]}</a> / Terms', f"Every {K['name']} word, A to Z", K["bn"] + "-র সব শব্দ", (f"{len(words)} words, one line each. The number opens the lesson.", "প্রতিটা শব্দ এক লাইনে। নম্বরে চাপলে পাঠটা খুলবে।"),
         f'  <main class="wrap">\n    <input type="search" id="q" placeholder="Search a word / শব্দ খুঁজুন" aria-label="Search the words">\n    <p id="none" class="note" hidden>Nothing found. · <span lang="bn">পাওয়া যায়নি।</span></p>\n    <dl class="terms all">{rows}</dl>\n  </main>', chs)
    print("built", len(chs), "chapters,", n, "lessons,", len(words), "words")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
