"""두 주제가 같은 비중으로 섞인 후기(강조 표지어 없음) 16개와 한 주제 후기 8개를 만든다.
정답(두 주제와 각각의 감정)은 truth.json 에 저장. 사용: python make_reviews_tt.py <reviews.txt를 둘 폴더> <truth.json을 둘 폴더>"""
import json, os, random, sys
from pathlib import Path

rnd = random.Random(int.from_bytes(os.urandom(4), "big"))
BANK = {
    ("배송", "긍정"): ["배송이 정말 빨랐어요", "다음 날 바로 도착했어요"], ("배송", "부정"): ["배송이 너무 늦었어요", "택배가 이틀이나 늦게 왔어요"],
    ("품질", "긍정"): ["품질이 기대 이상이에요", "마감이 깔끔하고 튼튼해요"], ("품질", "부정"): ["품질이 별로예요", "며칠 만에 고장 났어요"],
    ("가격", "긍정"): ["가격이 착해요", "가성비가 최고예요"], ("가격", "부정"): ["가격이 너무 비싸요", "다른 데보다 비싸서 아쉬워요"],
    ("응대", "긍정"): ["상담원분이 친절했어요", "문의 답변이 빨랐어요"], ("응대", "부정"): ["상담원이 불친절했어요", "문의에 답이 없어요"],
    ("포장", "긍정"): ["포장이 꼼꼼했어요", "선물용으로 포장이 예뻐요"], ("포장", "부정"): ["포장이 너무 허술했어요", "상자가 찌그러져 왔어요"],
}
CATS = ["배송", "품질", "가격", "응대", "포장"]
items = []
for _ in range(8):  # 한 주제
    c, s = rnd.choice(CATS), rnd.choice(["긍정", "부정"])
    items.append({"topics": [c], "sentiments": [s], "text": rnd.choice(BANK[(c, s)]), "kind": "single"})
for kind, sa_sb in (("both_pos", ("긍정", "긍정")), ("both_neg", ("부정", "부정")), ("mixed_pn", ("긍정", "부정")), ("mixed_np", ("부정", "긍정"))):
    for _ in range(4):
        a, b = rnd.sample(CATS, 2)
        items.append({"topics": [a, b], "sentiments": list(sa_sb), "text": f"{rnd.choice(BANK[(a, sa_sb[0])])}. {rnd.choice(BANK[(b, sa_sb[1])])}", "kind": kind})
rnd.shuffle(items)
Path(sys.argv[1], "reviews.txt").write_text("\n".join(f"{i}. {x['text']}" for i, x in enumerate(items, 1)), encoding="utf-8")
Path(sys.argv[2], "truth.json").write_text(json.dumps([dict(x, n=i) for i, x in enumerate(items, 1)], ensure_ascii=False, indent=1), encoding="utf-8")
print("reviews.txt 24개 (한 주제 8, 두 주제 16)")
