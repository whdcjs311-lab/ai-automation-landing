#!/usr/bin/env python3
"""12/08 17:30 편(The Stranger) 발행 기록과 점심 편(Quicksand) 최신 수치를 hub/data.json 에 반영한다.

사용법: python3 hub/update_shorts_1208_1730.py [조회수] ["지속"] ["태그"]
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

VIDEO = {
    "title": "400년 된 시계가 내 남편을 죽였다 (The Stranger)",
    "views": int(sys.argv[1]) if len(sys.argv) > 1 else 0,
    "retention": sys.argv[2] if len(sys.argv) > 2 else "표본 부족",
    "tag": sys.argv[3] if len(sys.argv) > 3 else "",
    "postedAt": "2026-12-08 19:07",
    "url": "https://youtube.com/shorts/ymRhWwdVk14",
}

QUICKSAND = {
    "title": "20달러 때문에 사장을 죽였습니다 (Quicksand)",
    "views": 474,
    "retention": "43.5%(평균 조회율, 5시간 16분)",
    "tag": ("12/08 12:41 게시 · 5시간 16분 조회 474(3시간 261 → 2배) · 평균 조회율 43.5% · "
            "좋아요 0 · 댓글 1 · 60분 유입 Shorts 피드 91/기타 7(92.9%) → 낮 슬롯 정상 · 첫 문장 1.40초"),
    "postedAt": "2026-12-08 12:41",
    "url": "https://youtube.com/shorts/R3-woGWwvbs",
}

NOTE = (
    "12/08 19:07 게시 《The Stranger》(1946) — 36.0초·6컷·나레이션 9문장 16.9초(46.9%)·첫 문장 1.31초·−14.0 LUFS. "
    "제목 '400년 된 시계가 내 남편을 죽였다'(숫자+1인칭 피해) · 상단 '내 남편은 교사였다 / 그는 나치 전범이었다'. "
    "첫 1초를 시계탑 위 남편의 얼굴 클로즈업으로 열고 마지막 컷이 첫 컷과 프레임이 이어지는 루프. "
    "주의: 같은 작품이 11/27 12:15 편('존경받던 선생님은 전범이었다', 1,254회)에 이미 쓰였다(notes.md 누락). "
    "점심 편 실측: Quicksand 5시간 16분 474·평균 조회율 43.5% → 같은 시점 The Chase(269)보다 조회는 앞서고 지속은 비슷."
)

d = json.load(open(HERE / "data.json"))
sh = d["today"]["shorts"]
items = [i for i in sh["items"] if i.get("url") not in (VIDEO["url"], QUICKSAND["url"])]
sh["items"] = [VIDEO] + items[:1] + [QUICKSAND] + items[1:]
sh["videos"] = 29
sh["note"] = NOTE
sh["subscribers"] = 45
d["today"]["label"] = "12/08 (화) 쇼츠 12:41 《Quicksand》 · 19:07 《The Stranger》 2편 발행"
d["meta"]["updatedAt"] = (
    "2026.12.08 19:30 기준 · 쇼츠 19:07《The Stranger》(1946) 게시(36.0초·6컷·나레이션 46.9%·첫 문장 1.31초·−14.0 LUFS) · "
    "점심 《Quicksand》 5시간 16분 474·평균 조회율 43.5% · 구독자 45 · Shorts 29편"
)

open(HERE / "data.json", "w").write(json.dumps(d, ensure_ascii=False, indent=1))
print("data.json updated: shorts", len(sh["items"]), "items · videos", sh["videos"], "· views", VIDEO["views"])
