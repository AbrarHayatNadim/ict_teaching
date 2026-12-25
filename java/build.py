"""Builds the Java course with the same page writer, pictures and players as the C course (../c).

python3 java/build.py ../abrarhayatnadim.github.io/teaching/java
"""
import hashlib
import importlib.util
import json
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import record as J

spec = importlib.util.spec_from_file_location("course", HERE.parent / "c/build.py")
B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)

B.ROOT = HERE
CACHE = Path("/tmp/java_recordings")
B.K.update(dir="java", home="Java", name="Java", bn="জাভা", title="Java, made easy", title_bn="জাভা, সহজ করে",
           note='The chapter order follows <i>Java: The Complete Reference</i>, 11th edition, by Herbert Schildt, so you can read along with your own copy. The explanations, stories and programs here are my own. · <span lang="bn">অধ্যায়ের ক্রম হারবার্ট শিল্ডের বই অনুযায়ী। ব্যাখ্যা, গল্প আর প্রোগ্রামগুলো আমার নিজের।</span>')
B.PARTS.update({"1": 'Part I. The language · <span lang="bn">ভাষা</span>', "17": 'Part II. The library · <span lang="bn">লাইব্রেরি</span>',
                "31": 'Part III. Windows with Swing · <span lang="bn">সুইং দিয়ে উইন্ডো</span>', "34": 'Part IV. Java at work · <span lang="bn">কাজে জাভা</span>', "A": 'Part V. Appendices · <span lang="bn">পরিশিষ্ট</span>'})


def run(code):
    src = HERE / "code" / code["file"]
    if not src.exists():
        B.problems.append(f"no program {code['file']}"); return None
    files = sorted(p for p in src.rglob("*") if p.is_file()) if src.is_dir() else [src]
    texts = [(str(p.relative_to(src)) if src.is_dir() else p.name, p.read_text(encoding="utf-8").rstrip("\n")) for p in files]
    key = hashlib.md5((json.dumps([texts, code]) + ((HERE / "record.py").read_text() if code.get("kind") == "RUN" else "") + (HERE / "Recorder.java").read_text()).encode()).hexdigest()
    CACHE.mkdir(exist_ok=True); f = CACHE / (key + ".json"); kind = code.get("kind")
    if not f.exists():
        print("running", code["file"], flush=True)
        if kind == "RUN": r = J.session(src)
        elif kind == "GUI": r = J.window(src, code["acts"], CACHE / key, code["rel"])
        else: r = J.record(src, code["in"], code["args"], code["jvm"], code["rel"], not code["plain"])
        f.write_text(json.dumps(r, ensure_ascii=False), encoding="utf-8")
    r = json.loads(f.read_text(encoding="utf-8")) | {"in": code.get("in", "")}
    if kind == "RUN": r["files"] = [t for t in texts if t[0] != "run.txt" and not t[0].startswith("_")]
    else: r["src"] = texts[0][1]
    if kind == "GUI":
        r["dir"] = str(CACHE / key)
        r["size"] = {n: struct.unpack(">II", (CACHE / key / n).read_bytes()[16:24]) for n in r["shots"]}
    if not code["plain"]: r = {k: r[k] for k in ("src", "in", "steps", "end", "out")}
    return r


def shots(out, chapters):
    (out / "assets/shots").mkdir()
    for c in chapters:
        for t in c["topics"]:
            for f in t["prog"].get("shots", []): shutil.copy(Path(t["prog"]["dir"]) / f, out / "assets/shots" / f)


B.run = run
B.K["after"] = shots
if __name__ == "__main__":
    B.main(Path(sys.argv[1]))
