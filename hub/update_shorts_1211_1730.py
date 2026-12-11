#!/usr/bin/env python3
"""2026-12-11 17:30 쇼츠 발행분과 직전 편 실측(12/11 점심 5시간 · 12/10 저녁 24시간)을 허브 data.json 에 반영."""
import json
from pathlib import Path

P = Path(__file__).resolve().parent / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))
s = d["today"]["shorts"]

s["subscribers"] = 46
s["videos"] = 35

NEW = {
    "title": "이틀 만에 나는 죽은 여자가 됐다 (My Name Is Julia Ross)",
    "views": 0,
    "retention": "—",
    "tag": ("12/11 17:5x 게시(스튜디오 표기) · 전체 공개 · 아동용 아님 · 저작권 검사 문제 없음 · "
            "게시 직후 조회 0·데이터 불충분(집계 전, 판정은 24시간 뒤) · CTA 댓글 1 · 고정은 일회성 인증 대기(태은님) · "
            "35편과 중복 없는 작품(audit_films.py 0건 + --check-src 0) · 36초 6컷·나레이션 49.7%·첫 문장 1.51초 · "
            "−13.8 LUFS/TP −2.1dBFS · 상단 제목 '이틀 만에 이름을 잃었다 / 날 죽이려는 집이었다'"),
    "postedAt": "2026-12-11 17:5x(스튜디오 표기)",
    "url": "https://youtube.com/shorts/YW0Fs0z7hXk",
}

SDN = {
    "views": 423,
    "retention": "13.2%(계속 시청) · 이탈 86.8% · 시청 0.3시간 · 좋아요 1 · 구독자 +0",
    "tag": ("12/11 12:34 게시 · **5시간 19분 423(콘텐츠 목록 368, 집계 차이) · 계속 시청 13.2%(이탈 86.8%) · "
            "60분 조회 21(피드 20·기타 1) · 시청 0.3시간 · 좋아요 1** → 배포는 정상(60분 피드 95%)인데 지속이 20% 아래. "
            "같은 시점 12/10 점심 《The Corpse Vanishes》는 29.6%였으므로 **12/12 12:34 24시간 값으로 최종 판정**(규칙 12·25)"),
}

KOD = {
    "views": 1089,
    "retention": "53.3%(계속 시청) · 이탈 46.7% · 시청 2.2시간 · 좋아요 1 · 구독자 +0",
    "tag": ("12/10 17:53 게시(스튜디오 표기) · **24시간(12/11 17:53) 1,089 · 계속 시청 53.3%(이탈 46.7%) · "
            "시청 2.2시간 · 좋아요 1 · Shorts 피드 97.1% / 검색 1.9% / 기타 0.9% · 순 시청자 0** → "
            "**24시간 기준 40% 이상 달성** → '1인칭 고백 훅 + 결말 선공개 + 루프'를 표준으로 고정(learning.md 기록). "
            "저녁 슬롯도 1,000 초과(규칙 35 유지)"),
}

items = s["items"]
items.insert(0, NEW)
for it in items:
    u = it.get("url", "")
    if u.endswith("Q39FIUq6dFY"):
        it.update(SDN)
    if u.endswith("-vHDeNCZGnI"):
        it.update(KOD)

s["slots"]["day"]["n"] = 12
s["slots"]["day"]["avg"] = 880
s["slots"]["evening"]["n"] = 13
s["slots"]["evening"]["avg"] = 398
s["slots"]["note"] = (
    "낮 12편 = 983·998·1013·996·272·978·963·981·983·986·987·423(진행) → 20% 이상 10편이 963~1,013에 몰림(상한 ~1,000 유지). "
    "저녁 13편 = 2·2·13·5·2·2·2·6·1,021·970·970·1,089·(진행) → 최근 3편이 970~1,089로 저녁 배포 정상화(규칙 35). "
    "**지속 50%대는 Dementia 13(62.6%)·Kiss of Death(53.3%) 2편**, 두 편 모두 1인칭 고백 훅 + 결말 선공개 구조. "
    "12/11 점심 《So Dark the Night》는 5시간 13.2%로 20% 아래(24시간 재확인)."
)

d["meta"]["updated"] = "2026-12-11"
d["meta"]["updatedAt"] = (
    "2026.12.11 18:0x 기준 · 쇼츠 12/11 저녁 《My Name Is Julia Ross》 게시(집계 전) · "
    "12/11 점심 《So Dark the Night》 5시간 423(계속 13.2%) · "
    "12/10 저녁 《Kiss of Death》 24시간 1,089(계속 53.3%·피드 97.1%) · 구독자 46 · Shorts 35편"
)
d["today"]["label"] = (
    "12/11 (금) 18:0x — 저녁 《My Name Is Julia Ross (1945)》 게시(전체 공개) · "
    "점심 5시간 423(계속 13.2%) · 12/10 저녁 24시간 1,089(계속 53.3%)"
)
note = d["today"]["perf"].get("note", "")
d["today"]["perf"]["note"] = (
    note + " · 쇼츠 12/11 저녁 My Name Is Julia Ross 게시(집계 전) / 점심 So Dark the Night 5시간 423(계속 13.2%, 60분 피드 20) / "
           "12/10 저녁 Kiss of Death 24시간 1,089(계속 53.3%, 피드 97.1%) — 24시간 40% 이상으로 1인칭 고백 훅 표준 고정 근거"
)

P.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok", len(items), "items ·", s["videos"], "videos")
