"""Notion에 저장했다 읽은 표를 원본과 셀 단위로 비교한다. 사용: python validation-data/table-roundtrip/compare.py
표기 차이(<b>, <code>, 글자 앞의 이스케이프 \\)는 풀어서 비교하고, 풀기 전에 달랐던 셀도 따로 센다."""
import re
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def cells(name):
    rows = [l for l in (here / name).read_text(encoding="utf-8").splitlines() if l.startswith("|") and not re.match(r"^\|[\s|-]+\|$", l)]
    return [[c.strip() for c in re.split(r"(?<!\\)\|", r)[1:-1]] for r in rows]


def plain(c):
    c = c.replace("<b>", "**").replace("</b>", "**").replace("<code>", "`").replace("</code>", "`")
    return re.sub(r"\\([<>~$|])", r"\1", c)


a, b = cells("source.md"), cells("readback.md")
assert len(a) == len(b) and all(len(x) == len(y) for x, y in zip(a, b)), f"행/열 수가 다름: {len(a)} vs {len(b)}"
total = sum(len(r) for r in a)
raw = [(i, x, y) for i, (ra, rb) in enumerate(zip(a, b)) for x, y in zip(ra, rb) if x != y]
real = [(i, x, y) for i, x, y in raw if plain(x) != plain(y)]
print(f"행 {len(a)}, 셀 {total} | 글자 그대로 다른 셀 {len(raw)} | 표기를 풀면 다른 셀 {len(real)}")
for i, x, y in raw:
    print(f"  {i}행: {x!r} -> {y!r}")
for i, x, y in real:
    print(f"  [내용 다름] {i}행: {x!r} -> {y!r}")
