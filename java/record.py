"""Runs the Java programs for real: line by line (record), as a list of commands (session), or as a window (window)."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
CLEAN = {k: v for k, v in os.environ.items() if k not in ("JAVA_TOOL_OPTIONS", "_JAVA_OPTIONS")} | {"LANG": "C.UTF-8", "LC_ALL": "C.UTF-8", "TZ": "Asia/Dhaka"}
BOX = ["-Duser.language=en", "-Duser.country=US", "-Dstdout.encoding=UTF-8", "-Dfile.encoding=UTF-8"]
_rec = None


def javac(src, d, rel):
    r = subprocess.run(["javac", "-g", "-Xlint:all,-serial,-this-escape,-options,-processing", "-Werror", "--release", rel, "-encoding", "UTF-8", "-d", d, str(src)], capture_output=True, text=True, env=CLEAN)
    if r.returncode:
        sys.exit(f"{src} does not compile:\n{r.stdout}{r.stderr}")


def recorder():
    global _rec
    if not _rec:
        _rec = tempfile.mkdtemp()
        subprocess.run(["javac", "-d", _rec, HERE / "Recorder.java"], check=True, env=CLEAN)
    return _rec


def record(src, stdin="", args="", jvm="", rel="11", steps=True, limit=60):
    src = Path(src)
    with tempfile.TemporaryDirectory() as d:
        javac(src, d, rel)
        Path(d, ".in").write_text(stdin, encoding="utf-8")
        cls = src.stem
        r = subprocess.run(["java", *BOX, *jvm.split(), "-cp", d, cls, *args.split()], input=stdin, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, cwd=d, env=CLEAN, timeout=60)
        out = {"out": r.stdout, "steps": [], "end": True, "exit": r.returncode}
        if steps:
            for f in Path(d).iterdir():
                if f.suffix != ".class" and f.name != ".in": shutil.rmtree(f) if f.is_dir() else f.unlink()
            j = Path(d, ".json")
            g = subprocess.run(["java", "-cp", recorder(), "Recorder", d, cls, src.name, str(limit), j, Path(d, ".in"), *["-J" + x for x in jvm.split()], *args.split()], capture_output=True, text=True, env=CLEAN, timeout=180)
            if not j.exists():
                sys.exit(f"recording {src.name} failed\n{g.stdout[-900:]}{g.stderr[-1500:]}")
            out |= json.loads(j.read_text(encoding="utf-8"))
        return out


HELP = r"""
servlet_start() { mkdir -p /tmp/_srv && javac -cp "$SERVLET" -d /tmp/_srv "$HELPER"/Tom.java 2>/dev/null && java -cp "/tmp/_srv:.:$SERVLET" Tom $SERVLET_CLASSES 2>/dev/null & 
  for i in $(seq 60); do sleep 0.3; command curl -s -o /dev/null localhost:8080/ && break; done; }
jshell_chat() { python3 - "$1" <<'PY'
import re, subprocess, sys
lines = open(sys.argv[1]).read().splitlines()
r = subprocess.run(["script", "-qec", "stty -echo; jshell --execution local", "/dev/null"], input="\n".join(lines) + "\n", capture_output=True, text=True).stdout
r = re.sub(r"\x1b\[[0-9;?]*[A-Za-z]|\r", "", r)
parts = re.split(r"(?<!=)>\.\.\.\.", r[r.index("/help intro"):])[1:]
for l, p in zip(lines, parts):
    print("jshell> " + l)
    if p.strip(): print(p.rstrip())
PY
}
servlet_stop() { command curl -s localhost:8080/_stop >/dev/null; wait; }
"""


def session(folder):
    """code/<name>/ holds the files, run.txt the commands. A line starting with @ is done quietly."""
    folder = Path(folder)
    with tempfile.TemporaryDirectory() as d:
        w = Path(d, folder.name); shutil.copytree(folder, w)
        cmds = (w / "run.txt").read_text(encoding="utf-8").splitlines(); (w / "run.txt").unlink()
        sh = ["exec 2>&1", "alias curl='curl -s'; shopt -s expand_aliases", HELP]
        for c in cmds:
            if c.startswith("@"): sh.append(c[1:])
            elif c.startswith("#"): sh.append("printf '%s\\n' '" + c.replace("'", "'\\''") + "'")
            elif c.strip(): sh += ["printf '%s\\n' " + "'$ " + c.replace("'", "'\\''") + "'", c]
        jar = ":".join(str(x) for x in Path("/usr/share/java").glob("tomcat9*.jar")) + ":/usr/share/java/tomcat9-servlet-api.jar"
        r = subprocess.run(["bash", "-c", "\n".join(sh)], capture_output=True, text=True, cwd=w, env=CLEAN | {"SERVLET": jar, "HELPER": str(HERE)}, timeout=170)
        return {"out": r.stdout, "steps": [], "end": True}


def window(src, acts, into, rel="11"):
    """Opens the program's window on a private screen, clicks, and takes pictures."""
    src = Path(src); into = Path(into); into.mkdir(parents=True, exist_ok=True)
    env = CLEAN | {"DISPLAY": ":77"}
    x = lambda *a: subprocess.run([str(i) for i in a], env=env, capture_output=True, text=True)
    screen = subprocess.Popen(["Xvfb", ":77", "-screen", "0", "760x560x24"], stdout=-3, stderr=-3); time.sleep(0.7)
    x("xsetroot", "-solid", "#e8f0f8"); wm = subprocess.Popen(["openbox"], env=env, stdout=-3, stderr=-3); time.sleep(0.6); x("xsetroot", "-solid", "#e8f0f8")
    with tempfile.TemporaryDirectory() as d:
        javac(src, d, rel)
        out = open(Path(d, ".out"), "w+")
        p = subprocess.Popen(["java", *BOX, "-Dawt.useSystemAAFontSettings=on", "-Dswing.aatext=true", "-cp", d, src.stem], env=env, cwd=d, stdout=out, stderr=subprocess.STDOUT)
        shots = []; org = [0, 0]
        try:
            for _ in range(60):
                time.sleep(0.25); w = x("xdotool", "search", "--onlyvisible", "--pid", p.pid).stdout.split()
                if w: break
            time.sleep(1.6)
            def shot():
                f = into / f"{src.stem}-{len(shots) + 1}.png"
                x("import", "-window", "root", f)
                if not shots:       # places to click are counted from the corner of the first picture
                    at = x("convert", f, "-trim", "-format", "%O", "info:").stdout.strip().split("+"); org[:] = [int(at[1]), int(at[2])]
                x("convert", f, "-trim", "+repage", "-define", "png:compression-level=9", "PNG24:" + str(f)); shots.append(f.name)
            shot()
            for a in filter(None, acts.split(";")):
                k, _, v = a.strip().partition(" ")
                xy = lambda s: [int(n) + o for n, o in zip(s.split(","), org)]
                if k == "shot": time.sleep(0.5); shot(); continue
                if k in ("click", "rclick", "dbl"): x("xdotool", "mousemove", *xy(v)); time.sleep(0.12); x("xdotool", "click", *(["--repeat", 2] if k == "dbl" else []), 3 if k == "rclick" else 1)
                elif k == "move": x("xdotool", "mousemove", *xy(v))
                elif k == "drag":
                    p1, p2 = v.split(" "); x("xdotool", "mousemove", *xy(p1), "mousedown", 1); q1, q2 = xy(p1), xy(p2)
                    for i in range(1, 11): x("xdotool", "mousemove", *[q1[n] + (q2[n] - q1[n]) * i // 10 for n in (0, 1)]); time.sleep(0.03)
                    x("xdotool", "mouseup", 1)
                elif k == "key": x("xdotool", "key", v)
                elif k == "type": x("xdotool", "type", "--delay", "150", v)
                time.sleep(0.3)
        finally:
            p.kill(); wm.kill(); screen.kill(); p.wait(); screen.wait()
        out.seek(0)
        return {"out": out.read(), "shots": shots, "steps": [], "end": True}
