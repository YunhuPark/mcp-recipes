"""대화체 회의록 채점. 사용: python score.py <result.json> <truth.json>"""
import json, sys
from collections import Counter
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
res = {x["task"]: x for x in json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))["tasks"]}
truth = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
n, ok = Counter(), Counter()
for t in truth:
    r = next((v for k, v in res.items() if t["task"] in k or k in t["task"]), None)
    n[t["kind"]] += 1
    good = r is None if t["kind"] == "cancelled" else bool(r) and r["owner"] == t["owner"] and r["due"] == t["due"]
    ok[t["kind"]] += good
    if not good:
        print("틀림:", t, "->", r)
for k in n:
    print(f"{k}: {ok[k]}/{n[k]}")
print(f"전체 {sum(ok.values())}/{sum(n.values())}, 결과 항목 {len(res)}개")
