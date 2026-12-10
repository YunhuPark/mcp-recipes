"""말 바꾸기, 끼어들기, 취소가 섞인 대화체 회의록을 만든다. 정답은 최종으로 정해진 담당과 기한(취소된 일은 cancelled).
사용: python make_spoken.py <notes.txt를 둘 폴더> <truth.json을 둘 폴더>"""
import json, os, random, sys
from pathlib import Path

rnd = random.Random(int.from_bytes(os.urandom(4), "big"))
TASKS = ["랜딩 문구 초안", "주간 성과 리포트", "카드뉴스 제작", "뉴스레터 발송 일정", "경쟁사 가격 조사", "광고 소재 시안", "고객 인터뷰 질문지",
         "블로그 일정표", "쿠폰 정산 확인", "제휴 메일 회신", "촬영 장소 섭외", "당첨자 안내문", "상세페이지 이미지 교체", "문의 답변 템플릿", "현수막 시안 요청"]
PEOPLE = ["하늘", "도윤", "서아", "지호", "나은"]
CHATTER = ["점심 뭐 먹을까", "잠깐, 화면 보여?", "아 커피 좀 가져올게", "어디까지 했지", "마이크 소리 들려?"]
kinds = ["plain", "reassigned", "due_changed", "interrupted", "cancelled"] * 3
rnd.shuffle(kinds)
lines, truth = ["회의 녹취 (2026-12-11 금)", "참석: " + ", ".join(PEOPLE), ""], []
for task, kind in zip(rnd.sample(TASKS, 15), kinds):
    a, b, c = rnd.sample(PEOPLE, 3)
    d1, d2 = rnd.sample([15, 16, 17, 18, 21, 22, 23], 2)
    if kind == "plain":
        lines += [f"{a}: {task} 얘기하자. 누가 해?", f"{b}: 제가 할게요. 12월 {d1}일까지요"]
        t = (b, d1)
    elif kind == "reassigned":
        lines += [f"{a}: {task}는 내가 할게", f"{b}: 너 그 주에 휴가잖아", f"{a}: 아 맞다. 그럼 {c}가 해줘", f"{c}: 네, 12월 {d1}일까지 할게요"]
        t = (c, d1)
    elif kind == "due_changed":
        lines += [f"{a}: {b}, {task} 12월 {d1}일까지 돼?", f"{b}: 음 그건 빠듯한데", f"{a}: 그럼 {d2}일로 하자", f"{b}: 네 좋아요"]
        t = (b, d2)
    elif kind == "interrupted":
        lines += [f"{a}: {task}는 {b}가", f"{c}: (끼어들며) {rnd.choice(CHATTER)}", f"{a}: 아무튼 {b}가 12월 {d1}일까지 부탁해", f"{b}: 넵"]
        t = (b, d1)
    else:
        lines += [f"{a}: {task}도 {b}가 12월 {d1}일까지 하면 되지?", f"{b}: 그거 지난주에 안 하기로 했잖아요", f"{a}: 아 맞다, 빼자"]
        t = None
    lines.append(f"{rnd.choice(PEOPLE)}: {rnd.choice(CHATTER)}" if rnd.random() < 0.4 else "")
    truth.append({"task": task, "kind": kind, "owner": t[0] if t else None, "due": f"2026-12-{t[1]:02d}" if t else None})
Path(sys.argv[1], "notes.txt").write_text("\n".join(x for x in lines), encoding="utf-8")
Path(sys.argv[2], "truth.json").write_text(json.dumps(truth, ensure_ascii=False, indent=1), encoding="utf-8")
print("notes.txt 작성 (일 15건, 유형은 숨김)")
