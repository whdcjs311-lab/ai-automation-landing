#!/usr/bin/env python3
"""2026-12-13 17:30 쇼츠 발행분(Beast from Haunted Cave)과 직전 편 실측
(12/12 저녁 24시간 판정 · 12/13 점심 4시간 57분 진행 중)을 허브 data.json 에 반영."""
import json
from pathlib import Path

P = Path(__file__).resolve().parent / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))
s = d["today"]["shorts"]

s["subscribers"] = 47
s["videos"] = 39

NEW = {
    "title": "괴물에게 동료를 먹히고 나도 죽었다 (Beast from Haunted Cave)",
    "views": 0,
    "retention": "—",
    "tag": ("12/13 17:5x 게시(스튜디오 표기 2026. 12. 13.) · 전체 공개 · 아동용 아님 · 저작권 검사 \"발견된 문제가 없습니다\" · "
            "게시 직후 조회 0(집계 전, 판정은 24시간 뒤) · CTA 댓글 1 · 고정은 일회성 인증 대기(태은님) · "
            "12/12 저녁 《The Brain That Wouldn't Die》 24시간 계속 시청 46.9%(40% 이상) → 규칙 25에 따라 1950~60년대 장르 공포·SF 축 유지 · "
            "39편과 중복 없는 작품(audit_films.py 38폴더 0건 + --check-src 0) · 눈·산장 배경(규칙 10 12월 셋째 주 소재) · "
            "36초 6컷·나레이션 18.3초 50.8%·첫 문장 1.50초 · 스테레오 −13.9 LUFS/TP −2.8dBFS · 상단 제목 '눈 속 동굴엔 괴물이 / 내가 마지막 불을 쐈다'"),
    "postedAt": "2026-12-13 17:5x(스튜디오 표기)",
    "url": "https://youtube.com/shorts/UZNUyKxVQvs",
}

BTWD = {
    "views": 1034,
    "retention": "46.9%(계속 시청) · 이탈 53.1% · 시청 3.0시간 · 좋아요 0 · 구독자 +1 · 24시간(23시간 47분)",
    "tag": ("12/12 17:48 게시 · **24시간(12/13 17:35, 23시간 47분) 1,034 · 계속 시청 46.9%(이탈 53.1%) · 시청 3.0시간 · "
            "좋아요 0 · 구독자 +1 · 유입 Shorts 피드 97.5%/검색 1.8%/기타 0.7%** → 40% 기준 통과, "
            "'1950~60년대 장르 공포·SF 축' 유지 확정(규칙 25). 18시간 31분 값(1,032 · 47.0%)과 사실상 동일"),
}

BOB = {
    "views": 2,
    "retention": "100%(표본 2명, 판정 불가) · 4시간 57분(진행 중)",
    "tag": ("12/13 12:38 게시 · 4시간 57분(12/13 17:35) **조회 2 · 60분 조회수 0 · 유입 '데이터 불충분' · 시청 0.0시간 · "
            "좋아요 0 · 평균 조회율 108%** → 배포가 아직 붙지 않은 상태. 규칙 12·35대로 24시간(12/14 12:38) 값으로만 판정"),
}

items = s["items"]
items.insert(0, NEW)
for it in items:
    u = it.get("url", "")
    if u.endswith("vft5K09QMrw"):
        it.update(BTWD)
    if u.endswith("cyBMSsUAUmU"):
        it.update(BOB)

s["slots"]["day"]["n"] = 15
s["slots"]["day"]["avg"] = 837
s["slots"]["evening"]["n"] = 15
s["slots"]["evening"]["avg"] = 273
s["slots"]["note"] = (
    "낮 15편 = 983·998·1013·996·272·978·963·981·983·986·987·961·1,032《The Wasp Woman》·(A Bucket of Blood 진행 중)·"
    "(Beast from Haunted Cave 진행 중) → 지속 20% 이상 편이 963~1,032에 모이는 상한 구조 유지. "
    "저녁 15편 = 2·2·13·5·2·2·2·6·1,021·970·1,089·970·1,034《The Brain That Wouldn't Die》·(12/13 저녁 진행 중) → "
    "최근 6편 970~1,089(규칙 35 유지). **지속 45% 이상은 Dementia 13(62.6%)·Wasp Woman(60.9%)·Kiss of Death(53.3%)·"
    "The Brain That Wouldn't Die(46.9%)** 4편."
)

s["channelStats"] = {
    "subscribers": 47,
    "shorts": 39,
    "views28d": "2.8만",
    "watch28d": "47.7시간",
    "views48h": 3129,
}

d["meta"]["updated"] = "2026-12-13"
d["meta"]["updatedAt"] = (
    "2026.12.13 17:5x 기준 · 쇼츠 12/13 저녁 《Beast from Haunted Cave》 게시(집계 전) · "
    "12/12 저녁 《The Brain That Wouldn't Die》 24시간 1,034(계속 46.9%) · "
    "12/13 점심 《A Bucket of Blood》 4시간 57분 조회 2(진행 중) · 구독자 47 · Shorts 39편"
)
d["today"]["label"] = (
    "12/13 (일) 17:5x — 저녁 《Beast from Haunted Cave (1959)》 게시(전체 공개) · "
    "12/12 저녁 《The Brain That Wouldn't Die》 24시간 1,034(계속 46.9% → 40% 기준 통과, 장르 공포·SF 축 유지) · "
    "12/13 점심 《A Bucket of Blood》 4시간 57분 조회 2(진행 중)"
)
note = d["today"]["perf"].get("note", "")
d["today"]["perf"]["note"] = (
    note + " · 쇼츠 12/13 저녁 Beast from Haunted Cave 게시(집계 전) / 12/12 저녁 The Brain That Wouldn't Die "
    "24시간 1,034(계속 46.9%, 구독자 +1) / 12/13 점심 A Bucket of Blood 4시간 57분 조회 2(진행 중)"
)

P.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok · items", len(items), "· videos", s["videos"])
