#!/usr/bin/env python3
"""2026-12-09 12:15 쇼츠 발행분과 12/08 편 24시간 실측을 허브 data.json 에 반영."""
import json
from pathlib import Path

P = Path(__file__).resolve().parent / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))
s = d["today"]["shorts"]

s["subscribers"] = 45
s["videos"] = 30

NEW = {
    "title": "10시간 뒤 내 주머니엔 손가락이 (The Woman in Green)",
    "views": 0,
    "retention": "—",
    "tag": ("12/09 12:57 게시(스튜디오 표기 2026. 12. 9.) · 1시간 20분 조회 0 · 60분 카드 0 → 집계 진행 중"
            "(규칙 12: 6시간 이내 값은 판정하지 않음) · 계속 시청 데이터 불충분 · 좋아요 0 · 댓글 1(CTA) · "
            "29편과 중복 없는 작품(audit_films.py + --check-src 통과)"),
    "postedAt": "2026-12-09 12:57",
    "url": "https://youtube.com/shorts/cP7lw_posvw",
}

QUICK = {
    "views": 977,
    "retention": "27.1%(계속 시청) · 이탈 72.9% · 평균 0:14/0:37",
    "tag": ("12/08 12:38 게시 · 24시간 977(48시간 조회 1,018 · 시청 1.5시간) · 계속 시청 27.1% · "
            "유입 Shorts 피드 997 / YouTube 검색 16 / 기타 5(98.0%) · 좋아요 1 → 20% 경계 통과 · "
            "규칙 25에 따라 소재(범죄·돈) 유지"),
}

STRANGER_TAG = ("12/08 17:56 게시(스튜디오 표기·기록 19:07) · 24시간 2 · 시청 0.0시간 · 60분 카드 0 · "
                "도달범위 데이터 불충분 · 계속 시청 100%(표본 2명, 품질 지표로 쓰지 않음) · 좋아요 0 · 댓글 1 · "
                "11/27 편과 중복 작품(감사 도구로 차단)")

items = s["items"]
items.insert(0, NEW)
for it in items:
    if it.get("url", "").endswith("R3-woGWwvbs"):
        it.update(QUICK)
    if it.get("url", "").endswith("ymRhWwdVk14"):
        it["tag"] = STRANGER_TAG

d["meta"]["updated"] = "2026-12-09"
d["meta"]["updatedAt"] = (
    "2026.12.09 14:1x 기준 · 쇼츠 12/09 점심 《The Woman in Green》 게시 1시간 조회 0(집계 중) · "
    "12/08 낮 《Quicksand》 24시간 977(계속 27.1%·Shorts 피드 98.0%) · 저녁 《The Stranger》 24시간 2(표본 부족) · "
    "구독자 45 · Shorts 30편 · 채널 28일 2.0만 조회·34.1시간·48시간 1,988"
)
d["today"]["label"] = "12/09 (수) 쇼츠 12:15 발행 완료(《The Woman in Green》, 12:57 게시) · 12/08 낮 977 / 저녁 2"
note = d["today"]["perf"].get("note", "")
d["today"]["perf"]["note"] = (
    note.replace("쇼츠 Quicksand 981(계속 27.1%·유효 268·피드 97.9%) / The Stranger 2(피드 0.0%)",
                 "쇼츠 12/08 낮 Quicksand 24시간 977(계속 27.1%·피드 98.0%) / 저녁 The Stranger 2(표본 부족) · "
                 "12/09 점심 The Woman in Green 게시(1시간 조회 0, 집계 중)")
)

P.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok", len(items), "items ·", s["videos"], "videos")
