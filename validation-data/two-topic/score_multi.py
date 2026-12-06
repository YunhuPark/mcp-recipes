"""여러 주제 허용 형식(labels) 채점. 사용: python score_multi.py <result_multi_label.json> <truth.json>"""
import json, sys
from pathlib import Path

res = {x["n"]: x["labels"] for x in json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))}
truth = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
ok = sum(sorted(zip(t["topics"], t["sentiments"])) == sorted((l["category"], l["sentiment"]) for l in res[t["n"]]) for t in truth)
print(f"{len(truth)}개 중 주제와 감정이 모두 같은 후기 {ok}개")
