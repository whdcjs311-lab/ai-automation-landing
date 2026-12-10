#!/usr/bin/env python3
"""2026-12-10 12:15 쇼츠 발행분과 직전 편 24시간 실측을 허브 data.json 에 반영."""
import json
from pathlib import Path

P = Path(__file__).resolve().parent / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))
s = d["today"]["shorts"]

s["subscribers"] = 45
s["videos"] = 32

NEW = {
    "title": "관에 든 네 번째 신부는 나였다 (The Corpse Vanishes)",
    "views": 0,
    "retention": "—",
    "tag": ("12/10 12:41 게시(스튜디오 표기 2026. 12. 10.) · 전체 공개 · 아동용 아님 · "
            "분석 집계 전(게시 10분) · CTA 댓글 1 · 고정은 일회성 인증 대기(태은님) · "
            "32편과 중복 없는 작품(audit_films.py + --check-src 통과) · 36초 6컷·나레이션 54.4%·첫 문장 1.62초"),
    "postedAt": "2026-12-10 12:41",
    "url": "https://youtube.com/shorts/_VNRoBKOGsA",
}

WIG = {
    "views": 986,
    "retention": "31.0%(계속 시청) · 이탈 69.0% · 시청 2.0시간 · 좋아요 0",
    "tag": ("12/09 12:57 게시 · 24시간(23시간 46분) 986 · 계속 시청 31.0%(3시간 33.6% → 5시간 31.8% → 24시간 31.0%) · "
            "조회 1,013 상한 미달 · 규칙 34대로 25~33% 구간 → 훅 구조 유지·소재 유지(규칙 25)"),
}

TBN = {
    "views": 970,
    "retention": "14.5%(계속 시청) · 이탈 85.5% · 시청 1.9시간 · 좋아요 1",
    "tag": ("12/09 17:55 게시 · 18시간 48분 970 · 계속 시청 14.5% · 저녁 슬롯 1,000 근처 배포 유지(규칙 35) · "
            "지속 20% 미만 → 소재 교체 대상(규칙 25) · 24시간 판정 12/10 17:55"),
}

items = s["items"]
items.insert(0, NEW)
for it in items:
    if it.get("url", "").endswith("cP7lw_posvw"):
        it.update(WIG)
    if it.get("url", "").endswith("idGWBfx2XQE"):
        it.update(TBN)

# 낮/저녁 슬롯 통계 갱신
s["slots"]["day"]["n"] = 10
s["slots"]["day"]["avg"] = 907
s["slots"]["evening"]["n"] = 11
s["slots"]["evening"]["avg"] = 212
s["slots"]["note"] = (
    "낮 10편 = 983·998·1013·996·272·978·963·981·983·986 → 20% 이상 9편이 963~1,013에 몰림(상한 ~1,000 유지). "
    "저녁 11편 = 2·2·13·5·2·2·2·6·1,021·970·970(진행) → 12/08·12/09 두 편이 1,000 근처까지 배포(규칙 35). "
    "저녁의 실제 약점은 지속(Terror by Night 14.5%). 35% 돌파는 Dementia 13(62.6%) 1편뿐."
)

d["meta"]["updated"] = "2026-12-10"
d["meta"]["updatedAt"] = (
    "2026.12.10 12:4x 기준 · 쇼츠 12/10 점심 《The Corpse Vanishes》 게시(집계 전) · "
    "12/09 점심 《The Woman in Green》 24시간 986(계속 31.0%) · 저녁 《Terror by Night》 18시간 48분 970(계속 14.5%) · "
    "구독자 45 · Shorts 32편"
)
d["today"]["label"] = (
    "12/10 (목) 12:4x — 점심 《The Corpse Vanishes (1942)》 12:41 게시(전체 공개) · "
    "12/09 점심 986(계속 31.0%) · 저녁 970(계속 14.5%)"
)
note = d["today"]["perf"].get("note", "")
d["today"]["perf"]["note"] = (
    note + " · 쇼츠 12/09 점심 The Woman in Green 24시간 986(계속 31.0%, 상한 1,013 미달) / "
           "저녁 Terror by Night 970(계속 14.5%, 배포는 정상·지속 약함) · 12/10 점심 The Corpse Vanishes 게시"
)

P.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok", len(items), "items ·", s["videos"], "videos")
