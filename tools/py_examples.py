"""Run every program in a code folder with sample input; write the website's example data (code + output).
usage: python3 tools/py_examples.py <code folder> <out.js>"""
import json, os, subprocess, sys
folder, out = sys.argv[1], sys.argv[2]
inputs = {"04_sum_two.py": ["50", "100"], "05_pass_fail.py": ["72"], "06_vote.py": ["16"], "07_even_odd.py": ["67"], "08_leap_year.py": ["2024"],
          "09_grade.py": ["76"], "10_vowel_match.py": ["e"], "11_largest.py": ["10", "30", "20"], "14_times_table.py": ["7"], "19_metre_feet.py": ["1", "25"]}
RUNNER = ("import builtins, json, sys\nvals = json.loads(sys.argv[2])\n"
          "def fake_input(prompt=''):\n    v = vals.pop(0)\n    print(str(prompt) + v)\n    return v\n"
          "builtins.input = fake_input\nsrc = open(sys.argv[1], encoding='utf-8').read()\nexec(compile(src, sys.argv[1], 'exec'), {'__name__': '__main__'})\n")
ex = []
for f in sorted(os.listdir(folder)):
    if not f.endswith(".py"):
        continue
    path = os.path.join(folder, f)
    code = open(path, encoding="utf-8").read()
    ins = inputs.get(f, [])
    r = subprocess.run([sys.executable, "-I", "-c", RUNNER, path, json.dumps(ins)], capture_output=True, text=True, timeout=10)
    if r.returncode:
        raise SystemExit(f + " failed: " + r.stderr)
    ex.append({"file": f, "title": code.splitlines()[0].lstrip("# ").strip(), "code": code, "inputs": ins, "output": r.stdout})
open(out, "w", encoding="utf-8").write("window.PY_EXAMPLES = " + json.dumps(ex, ensure_ascii=False, indent=1) + ";\n")
print("examples:", len(ex), "all ran")
