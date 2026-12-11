#!/usr/bin/env python3
"""2026-12-11 12:15 쇼츠 발행분과 직전 편 실측(점심 24시간 · 저녁 18시간)을 허브 data.json 에 반영."""
import json
from pathlib import Path

P = Path(__file__).resolve().parent / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))
s = d["today"]["shorts"]

s["subscribers"] = 46
s["videos"] = 34

NEW = {
    "title": "마을에서 셋이 죽고 범인은 나였다 (So Dark the Night)",
    "views": 0,
    "retention": "—",
    "tag": ("12/11 12:34 게시(스튜디오 표기) · 전체 공개 · 아동용 아님 · 저작권 검사 문제 없음 · "
            "게시 직후 조회 0·데이터 불충분(집계 전, 판정은 24시간 뒤) · CTA 댓글 1 · 고정은 일회성 인증 대기(태은님) · "
            "34편과 중복 없는 작품(audit_films.py 0건 + --check-src 0) · 36초 6컷·나레이션 50.0%·첫 문장 1.57초 · "
            "상단 제목 '마을에서 셋이 죽었다 / 범인은 나였다'"),
    "postedAt": "2026-12-11 12:34(스튜디오 표기)",
    "url": "https://youtube.com/shorts/Q39FIUq6dFY",
}

CV = {
    "views": 987,
    "retention": "29.6%(계속 시청) · 이탈 70.4% · 시청 1.5시간 · 좋아요 1 · 구독자 +1",
    "tag": ("12/10 12:41 게시 · **24시간(23시간 5x) 987 · 계속 시청 29.6%(이탈 70.4%) · 시청 1.5시간 · 좋아요 1 · "
            "Shorts 피드 97.6% / 검색 1.4% / 기타 1.0%** → 낮 슬롯 배포 정상, 지속 29.6%로 20% 경계 통과·28% 이상 → "
            "소재(범죄·괴담 누아르) 유지(규칙 25). 5시간 16분 983 → 24시간 987(사실상 정체, 상한 ~1,000 이내)"),
}

KOD = {
    "views": 1087,
    "retention": "53.2%(계속 시청) · 이탈 46.8% · 시청 2.2시간 · 좋아요 1",
    "tag": ("12/10 17:53 게시(스튜디오 표기) · **18시간 42분 1,087 · 계속 시청 53.2% · 시청 2.2시간 · 좋아요 1 · "
            "Shorts 피드 97.1% / 검색 1.9% / 기타 0.9%** → 저녁 슬롯 1,000 초과 배포(규칙 35 유지) + 지속 50%대는 "
            "채널 최고 수준(Dementia 13 62.6% 다음). 24시간 판정은 12/11 17:53"),
}

items = s["items"]
items.insert(0, NEW)
for it in items:
    if it.get("url", "").endswith("_VNRoBKOGsA"):
        it.update(CV)
    if it.get("url", "").endswith("-vHDeNCZGnI"):
        it.update(KOD)

s["slots"]["day"]["n"] = 11
s["slots"]["day"]["avg"] = 922
s["slots"]["evening"]["n"] = 12
s["slots"]["evening"]["avg"] = 340
s["slots"]["note"] = (
    "낮 11편 = 983·998·1013·996·272·978·963·981·983·986·987 → 20% 이상 10편이 963~1,013에 몰림(상한 ~1,000 유지, 평균 922). "
    "저녁 12편 = 2·2·13·5·2·2·2·6·1,021·970·970·1,087(진행) → 최근 4편이 970~1,087로 저녁 배포가 정상화(규칙 35). "
    "저녁 《Kiss of Death》 53.2%는 첫 1인칭 고백 훅+결말 선공개의 효과 후보(단일 표본, 24시간 확인 필요). "
    "35% 돌파는 Dementia 13(62.6%)·Kiss of Death(53.2%, 진행) 2편."
)

d["meta"]["updated"] = "2026-12-11"
d["meta"]["updatedAt"] = (
    "2026.12.11 12:4x 기준 · 쇼츠 12/11 점심 《So Dark the Night》 게시(집계 전) · "
    "12/10 점심 《The Corpse Vanishes》 24시간 987(계속 29.6%·피드 97.6%) · "
    "12/10 저녁 《Kiss of Death》 18시간 42분 1,087(계속 53.2%·피드 97.1%) · 구독자 46 · Shorts 34편"
)
d["today"]["label"] = (
    "12/11 (금) 12:4x — 점심 《So Dark the Night (1946)》 12:34 게시(전체 공개) · "
    "12/10 점심 987(계속 29.6%) · 저녁 1,087(계속 53.2%)"
)
note = d["today"]["perf"].get("note", "")
d["today"]["perf"]["note"] = (
    note + " · 쇼츠 12/10 점심 The Corpse Vanishes 24시간 987(계속 29.6%, 피드 97.6%) / "
           "저녁 Kiss of Death 18시간 42분 1,087(계속 53.2%, 피드 97.1%) · 12/11 점심 So Dark the Night 게시"
)

P.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok", len(items), "items ·", s["videos"], "videos")
