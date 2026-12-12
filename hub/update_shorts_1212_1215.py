#!/usr/bin/env python3
"""2026-12-12 12:15(실제 게시 12:43) 쇼츠 발행분과 직전 편 실측(12/11 점심 24시간 · 12/11 저녁 18시간)을 허브 data.json 에 반영."""
import json
from pathlib import Path

P = Path(__file__).resolve().parent / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))
s = d["today"]["shorts"]

s["subscribers"] = 46
s["videos"] = 36

NEW = {
    "title": "20년 젊어지려고 내가 셋을 죽였다 (The Wasp Woman)",
    "views": 0,
    "retention": "—",
    "tag": ("12/12 12:43 게시(스튜디오 표기) · 전체 공개 · 아동용 아님 · 저작권 검사 문제 없음 · "
            "게시 직후 조회 0·60분 조회 0·데이터 불충분(집계 전, 판정은 24시간 뒤) · CTA 댓글 1 · 고정은 일회성 인증 대기(태은님) · "
            "1940년대 누아르 밖 다른 시대·장르(SF 공포 1959)로 소재 교체(규칙 25) · 36편과 중복 없는 작품(audit_films.py 0건 + --check-src 0) · "
            "36초 6컷·나레이션 50.8%·첫 문장 1.57초 · −14.3 LUFS/TP −1.5dBFS · 상단 제목 '20년 젊어진 얼굴 / 그 밤엔 벌이었다'"),
    "postedAt": "2026-12-12 12:43(스튜디오 표기)",
    "url": "https://youtube.com/shorts/JjERSI5FXhs",
}

SDN = {
    "views": 961,
    "retention": "9.4%(계속 시청) · 이탈 90.6% · 시청 0.6시간 · 좋아요 1 · 구독자 +0",
    "tag": ("12/11 12:34 게시 · **24시간(12/12 12:18, 23시간 44분) 961 · 계속 시청 9.4%(이탈 90.6%) · "
            "시청 0.6시간 · 좋아요 1 · 구독자 +0 · 60분 조회수 32(Shorts 피드 31)** → 5시간 13.2% → 24시간 9.4%로 더 하락. "
            "**20% 미만 = 소재·서사 실패(규칙 25)** → 12/12 점심은 다른 시대·장르로 교체"),
}

MNJR = {
    "views": 519,
    "retention": "18.0%(계속 시청) · 이탈 82.0% · 시청 0.6시간 · 좋아요 1 · 평균 조회율 38%",
    "tag": ("12/11 17:51 게시 · **18시간 27분(12/12 12:18) 519 · 계속 시청 18.0%(이탈 82.0%) · 시청 0.6시간 · "
            "좋아요 1 · 구독자 +0 · 대시보드 평균 조회율 38%** → 20% 경계 아래, 최종 판정은 12/12 17:51 24시간 값"),
}

items = s["items"]
items.insert(0, NEW)
for it in items:
    u = it.get("url", "")
    if u.endswith("Q39FIUq6dFY"):
        it.update(SDN)
    if u.endswith("YW0Fs0z7hXk"):
        it.update(MNJR)

s["slots"]["day"]["n"] = 13
s["slots"]["day"]["avg"] = 840
s["slots"]["evening"]["n"] = 13
s["slots"]["evening"]["avg"] = 398
s["slots"]["note"] = (
    "낮 13편 = 983·998·1013·996·272·978·963·981·983·986·987·961·(진행) → 20% 이상 편이 963~1,013에 몰리던 상한 ~1,000은 유지되나 "
    "12/11 《So Dark the Night》가 **24시간 961·계속 시청 9.4%**로 지속이 무너졌다(조회는 상한 근처). "
    "저녁 13편 = 2·2·13·5·2·2·2·6·1,021·970·970·1,089·(진행) → 최근 3편 970~1,089(규칙 35 유지). "
    "**지속 50%대는 Dementia 13(62.6%)·Kiss of Death(53.3%) 2편**뿐이고, 둘 다 1인칭 고백 훅 + 결말 선공개 구조. "
    "12/12 점심은 그 구조를 유지한 채 소재만 SF 공포(1959)로 바꿔 지속 회복을 본다."
)
s["channelStats"] = {
    "subscribers": 46,
    "shorts": 36,
    "views28d": "2.6만",
    "watch28d": "44.3시간",
    "views48h": 3444,
}

d["meta"]["updated"] = "2026-12-12"
d["meta"]["updatedAt"] = (
    "2026.12.12 12:5x 기준 · 쇼츠 12/12 점심 《The Wasp Woman》 게시(집계 전) · "
    "12/11 점심 《So Dark the Night》 24시간 961(계속 9.4%) · 12/11 저녁 《My Name Is Julia Ross》 18시간 519(계속 18.0%) · "
    "구독자 46 · Shorts 36편"
)
d["today"]["label"] = (
    "12/12 (토) 12:5x — 점심 《The Wasp Woman (1959)》 게시(전체 공개) · "
    "12/11 점심 24시간 961(계속 9.4% → 소재 교체) · 12/11 저녁 18시간 519(계속 18.0%)"
)
note = d["today"]["perf"].get("note", "")
d["today"]["perf"]["note"] = (
    note + " · 쇼츠 12/12 점심 The Wasp Woman 게시(집계 전) / 12/11 점심 So Dark the Night 24시간 961(계속 9.4%, 60분 피드 31) → "
           "규칙 25로 소재 교체(1940년대 누아르 → 1959 SF 공포) / 12/11 저녁 My Name Is Julia Ross 18시간 27분 519(계속 18.0%)"
)

P.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok", len(items), "items ·", s["videos"], "videos")
