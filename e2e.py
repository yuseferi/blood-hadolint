"""Checks a built blood-hadolint's output and exit codes."""
import json, os, subprocess, sys, tempfile

tool = os.path.abspath(sys.argv[1])
tmp = tempfile.TemporaryDirectory()
def run(*args, text=None):
    p = subprocess.run([tool, *args], cwd=tmp.name, input=text, capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr

with open(os.path.join(tmp.name, "Dockerfile"), "w") as f: f.write("FROM debian\nRUN wget http://x\n")
code, out, _ = run()
assert code == 1 and [l.split()[:2] for l in out.splitlines()] == [["Dockerfile:1", "DL3006"], ["Dockerfile:2", "DL3047"]], (code, out)
assert run("--failure-threshold", "error")[0] == 0
assert run("--no-fail")[0] == 0
assert run("--ignore", "DL3006", "--ignore", "DL3047") == (0, "", "")
code, out, _ = run("--json", "-", text="FROM a:latest\n")
assert code == 1 and json.loads(out)[0]["code"] == "DL3007" and json.loads(out)[0]["file"] == "-"
assert run("missing")[0] == 2
assert run("--failure-threshold", "x")[0] == 2
print("e2e ok")
