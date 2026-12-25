"""Compile and run every C program in a folder with sample input; write the website's example data.
usage: python3 tools/c_examples.py <code folder> <out.js>"""
import json, os, subprocess, sys, tempfile
folder, out = sys.argv[1], sys.argv[2]
# (prompt shown by the program, what the student types)
INPUTS = {"04_sum_input.c": [("Enter two numbers: ", "12 18")], "05_celsius_to_fahrenheit.c": [("Temperature in Celsius: ", "37")],
          "07_grade.c": [("Enter marks: ", "75")], "08_eligible.c": [("Enter your age: ", "20")], "09_fizzbuzz.c": [("Enter a number: ", "15")],
          "14_times_table.c": [("Enter a number: ", "7")], "18_linear_search.c": [("Number to find: ", "21")], "19_string_length.c": [("Enter a word: ", "Bangla")],
          "20_strcmp.c": [("Enter two words: ", "apple mango")], "21_math_functions.c": [("Number for square root: ", "16"), ("x and y for x to the power y: ", "2 10")],
          "22_user_function.c": [("Celsius: ", "37")], "23_gcd.c": [("Enter two numbers: ", "12 18")]}
tmp = tempfile.mkdtemp()
ex = []
for f in sorted(os.listdir(folder)):
    if not f.endswith(".c"):
        continue
    src = os.path.join(folder, f); exe = os.path.join(tmp, f[:-2])
    c = subprocess.run(["gcc", "-Wall", "-Wextra", "-Werror", "-o", exe, src, "-lm"], capture_output=True, text=True)
    if c.returncode:
        raise SystemExit(f + " does not compile:\n" + c.stderr)
    pairs = INPUTS.get(f, [])
    r = subprocess.run([exe], input="\n".join(v for _, v in pairs) + "\n", capture_output=True, text=True, timeout=10)
    if r.returncode:
        raise SystemExit(f + " exited with " + str(r.returncode))
    shown, pos = r.stdout, 0
    for prompt, val in pairs:
        i = shown.find(prompt, pos)
        if i < 0:
            raise SystemExit(f + ": prompt not found: " + prompt)
        j = i + len(prompt)
        shown = shown[:j] + val + "\n" + shown[j:]
        pos = j + len(val) + 1
    code = open(src, encoding="utf-8").read()
    title = code.splitlines()[0].strip("/* ").strip()
    ex.append({"file": f, "title": title, "code": code, "inputs": [v for _, v in pairs], "output": shown})
open(out, "w", encoding="utf-8").write("window.C_EXAMPLES = " + json.dumps(ex, ensure_ascii=False, indent=1) + ";\n")
print("C examples:", len(ex), "compiled with -Wall -Wextra -Werror and ran")
