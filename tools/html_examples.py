"""Write the website's live-editor examples from a folder of .html files.
usage: python3 tools/html_examples.py <code folder> <out.js>"""
import json, os, re, sys
folder, out = sys.argv[1], sys.argv[2]
ex = []
for f in sorted(os.listdir(folder)):
    if f.endswith(".html"):
        code = open(os.path.join(folder, f), encoding="utf-8").read()
        title = re.search(r"<title>(.*?)</title>", code).group(1)
        ex.append({"file": f, "title": title, "code": code})
open(out, "w", encoding="utf-8").write("window.HTML_EXAMPLES = " + json.dumps(ex, ensure_ascii=False, indent=1) + ";\n")
print("html examples:", len(ex))
