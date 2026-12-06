"""두 주제 후기 시험 채점. 사용: python score.py <result.json> <truth.json>
한 주제 후기는 주제와 감정이 맞는지, 두 주제 후기는 고른 주제가 둘 중 하나인지, 첫 문장의 주제인지, 고른 주제의 감정이 맞는지, 두 번째 주제 정보가 남았는지를 센다."""
import json, sys
from collections import defaultdict
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
res = {x["n"]: x for x in json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))}
truth = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
print("결과 항목 수", len(res), "| 결과의 키:", sorted({k for x in res.values() for k in x}))
s = [t for t in truth if t["kind"] == "single"]
print(f"한 주제 {len(s)}개: 주제 {sum(res[t['n']]['category'] == t['topics'][0] for t in s)}/{len(s)}, 감정 {sum(res[t['n']]['sentiment'] == t['sentiments'][0] for t in s)}/{len(s)}")
m = [t for t in truth if t["kind"] != "single"]
by = defaultdict(lambda: defaultdict(int))
for t in m:
    r = res[t["n"]]
    c = r["category"]
    inn = c in t["topics"]
    by[t["kind"]]["n"] += 1
    by[t["kind"]]["고른 주제가 둘 중 하나"] += inn
    by[t["kind"]]["첫 문장 주제"] += c == t["topics"][0]
    by[t["kind"]]["고른 주제의 감정 일치"] += inn and r["sentiment"] == t["sentiments"][t["topics"].index(c)]
    by[t["kind"]]["두 번째 주제 정보 남음"] += isinstance(c, list) or any(k for k in r if k not in ("n", "category", "sentiment"))
tot = defaultdict(int)
for k, v in by.items():
    print(k, dict(v))
    for a, b in v.items():
        tot[a] += b
print(f"두 주제 {len(m)}개 합계:", dict(tot))
