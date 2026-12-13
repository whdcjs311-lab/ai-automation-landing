#!/usr/bin/env python3
"""2026-12-13 12:15 쇼츠 발행분(A Bucket of Blood)과 직전 편 실측
(12/12 점심 24시간 · 12/12 저녁 18시간)을 허브 data.json 에 반영."""
import json
from pathlib import Path

P = Path(__file__).resolve().parent / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))
s = d["today"]["shorts"]

s["subscribers"] = 47
s["videos"] = 38

NEW = {
    "title": "내가 죽인 셋이 전시장에 섰다 (A Bucket of Blood)",
    "views": 0,
    "retention": "—",
    "tag": ("12/13 12:4x 게시(스튜디오 표기 2026. 12. 13.) · 전체 공개 · 아동용 아님 · 저작권 검사 문제 없음 · "
            "게시 직후 조회 0(집계 전, 판정은 24시간 뒤) · CTA 댓글 1 · 고정은 일회성 인증 대기(태은님) · "
            "12/12 점심 《The Wasp Woman》 24시간 계속 시청 60.9%(40% 이상) → 규칙 25에 따라 1950~60년대 장르 공포·SF 축 유지 · "
            "38편과 중복 없는 작품(audit_films.py 37폴더 0건 + --check-src 0) · "
            "36초 6컷·나레이션 19.5초 54.2%·첫 문장 1.52초 · −13.9 LUFS/TP −3.0dBFS · 상단 제목 '조각상이 사람이었다 / 마지막 작품은 나였다'"),
    "postedAt": "2026-12-13 12:4x(스튜디오 표기)",
    "url": "https://youtube.com/shorts/cyBMSsUAUmU",
}

WW = {
    "views": 1032,
    "retention": "60.9%(계속 시청) · 이탈 39.1% · 시청 2.5시간 · 좋아요 2 · 24시간(23시간 36분)",
    "tag": ("12/12 12:43 게시 · **24시간(12/13 12:19, 23시간 36분) 1,032 · 계속 시청 60.9%(이탈 39.1%) · 시청 2.5시간 · "
            "좋아요 2 · 구독자 +0 · 유입 Shorts 피드 96.4%/검색 1.8%/기타 1.7% · 순 시청자 604** → "
            "**24시간 40% 기준 통과 = '1950~60년대 장르 공포·SF 축' 유지 확정(규칙 25)**. 채널 역대 2위 지속(《Dementia 13》 62.6% 다음)"),
}

BTWD = {
    "views": 1032,
    "retention": "47.0%(계속 시청) · 시청 3.0시간 · 좋아요 0 · 구독자 +1 · 18시간 31분(진행 중)",
    "tag": ("12/12 17:48 게시 · **18시간 31분(12/13 12:19) 1,032 · 계속 시청 47.0% · 시청 3.0시간 · 좋아요 0 · 구독자 +1** · "
            "유입 Shorts 피드 97.5%/검색 1.8%/기타 0.7% → 18시간 만에 상한 1,000 돌파. 24시간 최종 판정은 12/13 17:48"),
}

items = s["items"]
items.insert(0, NEW)
for it in items:
    u = it.get("url", "")
    if u.endswith("JjERSI5FXhs"):
        it.update(WW)
    if u.endswith("vft5K09QMrw"):
        it.update(BTWD)

s["slots"]["day"]["n"] = 14
s["slots"]["day"]["avg"] = 866
s["slots"]["evening"]["n"] = 14
s["slots"]["evening"]["avg"] = 292
s["slots"]["note"] = (
    "낮 14편 = 983·998·1013·996·272·978·963·981·983·986·987·961·1,032《The Wasp Woman》·(12/13 진행 중) → "
    "**《The Wasp Woman》 1,032 · 24시간 계속 시청 60.9%로 40% 기준 통과** — '1인칭 고백 훅 + 결말 선공개 + 루프' + 1950~60년대 장르 공포 축 유지. "
    "저녁 14편 = 2·2·13·5·2·2·2·6·1,021·970·1,089·970·1,032(18시간, 진행) → 최근 5편 970~1,089(규칙 35 유지). "
    "**지속 47% 이상은 Dementia 13(62.6%)·Wasp Woman(60.9%)·Kiss of Death(53.3%)·The Brain That Wouldn't Die(47.0%, 18시간)** 4편."
)
s["channelStats"] = {
    "subscribers": 47,
    "shorts": 38,
    "views28d": "2.9만",
    "watch28d": "47.7시간",
    "views48h": 4862,
}

d["meta"]["updated"] = "2026-12-13"
d["meta"]["updatedAt"] = (
    "2026.12.13 12:4x 기준 · 쇼츠 12/13 점심 《A Bucket of Blood》 게시(집계 전) · "
    "12/12 점심 《The Wasp Woman》 24시간 1,032(계속 60.9%) · 12/12 저녁 《The Brain That Wouldn't Die》 18시간 1,032(계속 47.0%, 구독 +1) · "
    "구독자 47 · Shorts 38편"
)
d["today"]["label"] = (
    "12/13 (일) 12:4x — 점심 《A Bucket of Blood (1959)》 게시(전체 공개) · "
    "12/12 점심 《The Wasp Woman》 24시간 1,032(계속 60.9% → 40% 기준 통과) · 12/12 저녁 《The Brain That Wouldn't Die》 18시간 1,032(계속 47.0%)"
)
note = d["today"]["perf"].get("note", "")
d["today"]["perf"]["note"] = (
    note + " · 쇼츠 12/13 점심 A Bucket of Blood 게시(집계 전) / 12/12 점심 The Wasp Woman 24시간 1,032(계속 60.9%, 좋아요 2) / "
    "12/12 저녁 The Brain That Wouldn't Die 18시간 1,032(계속 47.0%, 구독자 +1)"
)

P.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok · items", len(items), "· videos", s["videos"])
