"""Records a real run of a C program, line by line, with gdb.

record(path, stdin="", args="") -> {"steps": [{"l": line, "f": [[function, [[name, value], ...]], ...], "o": output so far}], "out": ..., "code": exit status}
Uninitialised variables are filled with a known pattern by gcc, so they can be shown honestly as "?".
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

GDB = r'''
import gdb, json, os
SRC, OUT, LIMIT = os.environ["C_SRC"], os.environ["C_OUT"], int(os.environ["C_LIMIT"])
steps, heap = [], {}
C = gdb
def raw(v):
    try: return bytes(gdb.selected_inferior().read_memory(int(v.address), v.type.sizeof))
    except Exception: return b""
def unset(v): b = raw(v); return bool(b) and set(b) == {0xFE}
def text(p):
    try:
        s = p.string(errors="replace", length=-1)
        return '"' + s[:28].replace("\n", "\\n").replace("\t", "\\t") + ('…' if len(s) > 28 else "") + '"'
    except Exception: return "?"
def show(v, names, depth=0):
    t = v.type.strip_typedefs(); k = t.code
    if unset(v): return "?"
    if k == C.TYPE_CODE_ARRAY:
        n = t.range()[1] + 1; e = t.target().strip_typedefs()
        if e.sizeof == 1 and e.code == C.TYPE_CODE_INT:
            b = raw(v)
            if 0 in b and b"\xfe" not in b[:b.index(0)]: return '"' + b[:b.index(0)].decode("utf8", "replace").replace("\n", "\\n") + '"'
            return "[" + " ".join("?" if c == 0xFE else "\\0" if c == 0 else "\\n" if c == 10 else chr(c) for c in b[:12]) + "]"
        return ["[]"] + [show(v[i], names, depth + 1) for i in range(min(n, 12))]
    if k in (C.TYPE_CODE_STRUCT, C.TYPE_CODE_UNION):
        if t.name in ("_IO_FILE", "__dirstream"): return "file"
        return "{" + ", ".join(f.name + "=" + flat(show(v[f.name], names, depth + 1)) for f in t.fields() if f.name) + "}"
    if k == C.TYPE_CODE_PTR:
        a = int(v)
        if a == 0: return "NULL"
        e = t.target().strip_typedefs()
        if e.code == C.TYPE_CODE_FUNC: return "→ " + str(v.dereference()).split("<")[-1].split("+")[0].rstrip(">").split(" ")[-1] + "()"
        if e.code == C.TYPE_CODE_STRUCT and e.name in ("_IO_FILE", "__dirstream"): return "→ file"
        if e.sizeof == 1 and e.code == C.TYPE_CODE_INT:
            s = text(v)
            for base, (nm, size, es) in names.items():
                if base <= a < base + size and es == 1: return "→ " + nm + ("[%d]" % (a - base) if a > base else "") + " " + s
            return s
        for base, (nm, size, es) in names.items():
            if base <= a <= base + size and (a < base + size or size > es): return "→ " + nm + ("[%d]" % ((a - base) // es) if es < size else "")
        if e.code == C.TYPE_CODE_VOID: return "→ memory"
        if a not in heap: heap[a] = ("box %d" % (len(heap) + 1), v)
        return "→ " + heap[a][0]
    if k == C.TYPE_CODE_INT and t.sizeof == 1:
        c = int(v)
        return {0: "'\\0'", 10: "'\\n'", 9: "'\\t'"}.get(c, "'" + chr(c) + "'" if 32 <= c < 127 else str(c))
    if k == C.TYPE_CODE_FLT:
        return "%.6g" % float(v)
    return str(v)
def letter(n, v, x):
    return x + " '" + chr(int(x)) + "'" if n in ("c", "ch") and x.isdigit() and 32 < int(x) < 127 else x
def flat(x): return "[" + ", ".join(flat(i) for i in x[1:]) + "]" if isinstance(x, list) else x
def variables(frame):
    line, seen, out = frame.find_sal().line, set(), []
    try: b = frame.block()
    except RuntimeError: return out
    blocks = []
    while b is not None:
        blocks.append(b)
        if b.function: break
        b = b.superblock
    for b in reversed(blocks):
        for s in b:
            if (s.is_variable or s.is_argument) and s.name not in seen and s.symtab and s.symtab.filename.endswith(os.path.basename(SRC)):
                if s.is_argument or s.line < line:
                    seen.add(s.name); out.append((s.name, s.value(frame)))
    return out
def globs():
    out = []; st = gdb.newest_frame().find_sal().symtab
    if not st: return out
    for b in (st.global_block(), st.static_block()):
        for s in b:
            if s.is_variable and s.symtab.filename.endswith(os.path.basename(SRC)) and s.addr_class != gdb.SYMBOL_LOC_CONST:
                out.append((s.name, s.value()))
    return out
def reg(names, prefix, vs):
    for n, v in vs:
        if v.address is not None and not v.is_optimized_out:
            t = v.type.strip_typedefs(); es = t.target().sizeof if t.code == C.TYPE_CODE_ARRAY else t.sizeof
            names.setdefault(int(v.address), (n, t.sizeof, es))
gdb.execute("set pagination off"); gdb.execute("set confirm off"); gdb.execute("set disable-randomization on")
gdb.execute("skip -gfi /usr/*"); gdb.execute("break main")
alive = [True]; code = [0]; freed = set()
class Free(gdb.Breakpoint):
    def stop(self):
        a = int(gdb.parse_and_eval("$rdi"))
        if a: freed.add(a)
        return False
def bye(e): alive[0] = False; code[0] = getattr(e, "exit_code", 0)
gdb.events.exited.connect(bye)
gdb.execute("set environment MALLOC_PERTURB_ 1")
gdb.execute("run " + os.environ["C_ARGS"] + " < " + os.environ["C_IN"] + " > " + OUT + " 2>&1", to_string=True)
fb = Free("free", internal=True); fb.silent = True
turns = 0
while alive[0] and len(steps) < LIMIT and turns < 4000:
    turns += 1
    fr = gdb.newest_frame(); sal = fr.find_sal()
    if not sal.symtab or not sal.symtab.filename.endswith(os.path.basename(SRC)):
        gdb.execute("finish" if fr.older() else "continue", to_string=True); continue
    frames, f = [], fr
    while f and f.is_valid():
        if f.find_sal().symtab and f.find_sal().symtab.filename.endswith(os.path.basename(SRC)): frames.append((f.name(), variables(f)))
        f = f.older()
    g = globs(); names = {}
    for nm, vs in frames: reg(names, nm, vs)
    reg(names, "", g); before = set(heap)
    pic = []
    if g: pic.append(["global", [[n, show(v, names)] for n, v in g]])
    for nm, vs in reversed(frames): pic.append([nm + "()", [[n, letter(n, v, show(v, names)) if v.type.strip_typedefs().code == C.TYPE_CODE_INT else show(v, names)] for n, v in vs]])
    # things on the heap that something still points to
    boxes, done = [], set()
    import re as _re
    todo = _re.findall(r"→ (box \d+)", json.dumps(pic, ensure_ascii=False))
    while todo and len(boxes) < 8:
        b = todo.pop(0)
        if b in done: continue
        done.add(b); v = [x[1] for x in heap.values() if x[0] == b][0]
        try: s = "freed" if int(v) in freed else show(v.dereference(), names)
        except Exception: s = "?"
        boxes.append([b, s]); todo += _re.findall(r"→ (box \d+)", json.dumps(s, ensure_ascii=False))
    if boxes: pic.append(["heap", boxes])
    now = {"l": sal.line, "f": pic, "o": open(OUT, errors="replace").read()}
    if not steps or steps[-1] != now: steps.append(now)
    gdb.execute("step", to_string=True)
if alive[0]: gdb.execute("kill", to_string=True)
json.dump({"steps": steps, "end": not alive[0], "code": code[0]}, open(os.environ["C_JSON"], "w"), ensure_ascii=False)
'''


def compile_c(src, exe, extra=()):
    r = subprocess.run(["gcc", "-std=gnu11", "-Wall", "-Wextra", "-Werror", *extra, "-o", exe, str(src), "-lm"], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"{src} does not compile:\n{r.stderr}")


def record(src, stdin="", args="", limit=70):
    src = Path(src).resolve()
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        (d / "in").write_text(stdin); (d / "g.py").write_text(GDB)
        (d / "u.c").write_text("#include <stdio.h>\n__attribute__((constructor)) static void u(void){setvbuf(stdout,0,_IONBF,0);}\n")
        compile_c(src, d / "plain", ["-O1"])
        r = subprocess.run([str(d / "plain"), *args.split()], input=stdin, capture_output=True, text=True, cwd=d, timeout=20)
        subprocess.run(["gcc", "-std=gnu11", "-g", "-O0", "-ftrivial-auto-var-init=pattern", "-o", d / "x", src, d / "u.c", "-lm"], check=True, cwd=d)
        env = {"C_SRC": str(src), "C_OUT": str(d / "out"), "C_IN": str(d / "in"), "C_ARGS": args, "C_JSON": str(d / "j"), "C_LIMIT": str(limit), "PATH": "/usr/bin:/bin", "HOME": str(d)}
        g = subprocess.run(["gdb", "-q", "-nx", "-batch", "-x", d / "g.py", d / "x"], capture_output=True, text=True, env=env, cwd=d, timeout=120)
        if not (d / "j").exists():
            sys.exit(f"recording {src.name} failed\n{g.stdout[-800:]}\n{g.stderr[-1500:]}")
        rec = json.loads((d / "j").read_text())
        rec["out"] = r.stdout + r.stderr
        rec["exit"] = r.returncode
        return rec


if __name__ == "__main__":
    r = record(sys.argv[1], *(sys.argv[2:4]))
    for s in r["steps"]:
        print(s["l"], s["f"], repr(s["o"]))
    print(r["out"], r["end"], r["exit"])
