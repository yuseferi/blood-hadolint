"""Compares blood-hadolint with the original hadolint on a folder of Dockerfiles.

usage: compare.py BLOOD_HADOLINT FOLDER [-v]"""
import collections, json, pathlib, re, subprocess, sys

tool, folder, verbose = sys.argv[1], pathlib.Path(sys.argv[2]), "-v" in sys.argv
rules = set(re.findall(r'"(DL\d+)" =>', (pathlib.Path(__file__).parent / "rules.blood").read_text()))
both, ours, theirs, files, unread = (collections.Counter() for _ in range(3)), None, None, 0, 0
same, only_us, only_them = both
def run(cmd):
    return json.loads(subprocess.run(cmd, capture_output=True, text=True).stdout or "[]")
for f in sorted(folder.iterdir()):
    want = run(["hadolint", "--no-fail", "--format", "json", str(f)])
    if any(w["code"] == "DL1000" for w in want): unread += 1; continue
    files += 1
    a = {(x["line"], x["code"]) for x in run([tool, "--json", str(f)])}
    b = {(x["line"], x["code"]) for x in want if x["code"] in rules}
    for name, group in ((same, a & b), (only_us, a - b), (only_them, b - a)):
        for _, code in group: name[code] += 1
    if verbose:
        text = f.read_text(errors="replace").split("\n")
        for who, group in (("us  ", a - b), ("them", b - a)):
            for line, code in sorted(group): print(who, code, f"{f.name}:{line}", " ".join(t.strip() for t in text[line - 1:line + 5])[:230])
n = sum(same.values())
print(f"{files} files, {unread} that hadolint cannot read left out. Same: {n}, only ours: {sum(only_us.values())}, only hadolint's: {sum(only_them.values())}")
for code in sorted(rules):
    if only_us[code] or only_them[code]: print(f"  {code}: same {same[code]}, only ours {only_us[code]}, only hadolint's {only_them[code]}")
