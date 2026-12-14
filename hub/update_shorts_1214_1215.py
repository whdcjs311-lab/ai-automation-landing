#!/usr/bin/env python3
"""2026-12-14 12:15 쇼츠 발행분(Plan 9 from Outer Space)과 직전 편 실측
(12/13 점심 24시간 판정 · 12/13 저녁 18시간 22분)을 허브 data.json 에 반영."""
import json
from pathlib import Path

P = Path(__file__).resolve().parent / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))
s = d["today"]["shorts"]

s["subscribers"] = 47
s["videos"] = 40

NEW = {
    "title": "무덤에서 걸어 나온 내가 사람을 죽였다 (Plan 9 from Outer Space)",
    "views": 0,
    "retention": "—",
    "tag": ("12/14 12:15 슬롯 게시(스튜디오 표기 2026. 12. 14.) · 전체 공개 · 아동용 아님 · 저작권 검사 \"발견된 문제가 없습니다\" · "
            "게시 직후 조회 0(집계 전, 판정은 24시간 뒤) · CTA 댓글 1 · 고정은 일회성 인증 대기(태은님) · "
            "12/13 저녁 《Beast from Haunted Cave》 18시간 25.5%(20~28%) → 소재 축(1950~60년대 장르 공포·SF) 유지 + 훅 구조 조정(규칙 25) · "
            "40편과 중복 없는 작품(audit_films.py 39폴더 0건 + --check-src 0) · 에드 우드 작품 첫 사용 · "
            "36초 6컷·나레이션 19.6초 54.4%·첫 문장 1.85초 · 스테레오 −14.0 LUFS/TP −2.8dBFS · 상단 제목 '관 뚜껑이 열렸다 / 내가 먼저 걸어 나갔다' · "
            "이 아이템은 0:a:1에 해설 트랙이 있어 메인(0:a:0)만 사용"),
    "postedAt": "2026-12-14 12:54(스튜디오 표기)",
    "url": "https://youtube.com/shorts/-nHBTRqhbT0",
}

BOB = {
    "views": 6,
    "retention": "100%(표본 3명, 판정 불가) · 24시간(23시간 43분)",
    "tag": ("12/13 12:38 게시 · **24시간(12/14 12:21, 23시간 43분) 조회 6 · 유효 3 · 평균 시청 0:26/0:36 · 시청 0.0시간 · "
            "좋아요 0 · 유입 Shorts 피드 0.0%(검색 66.7%/기타 33.3%) · 60분 조회 0** → 공개·제한 없음인데 피드에 배포되지 않은 "
            "'피드 미배포'(낮 슬롯 첫 사례). 같은 날 저녁 편은 1,035로 정상이라 채널 제한 아님. 지속 표본이 없어 소재 판정 근거로 쓰지 않음"),
}

BFHC = {
    "views": 1035,
    "retention": "25.5%(계속 시청) · 이탈 74.5% · 시청 1.3시간 · 좋아요 0 · 구독자 +0 · 18시간 22분",
    "tag": ("12/13 17:59 게시 · **18시간 22분(12/14 12:21) 조회 1,035 · 계속 시청 25.5%(이탈 74.5%) · 시청 1.3시간 · "
            "좋아요 0 · 구독자 +0** → 20~28% 구간 = 소재 축 유지·훅 구조 조정(규칙 25). 24시간 최종 판정은 12/14 17:59"),
}

items = s["items"]
items.insert(0, NEW)
for it in items:
    u = it.get("url", "")
    if u.endswith("cyBMSsUAUmU"):
        it.update(BOB)
    if u.endswith("UZNUyKxVQvs"):
        it.update(BFHC)

s["slots"]["day"]["n"] = 16
s["slots"]["day"]["avg"] = 785
s["slots"]["evening"]["n"] = 16
s["slots"]["evening"]["avg"] = 321
s["slots"]["note"] = (
    "낮 16편 = 983·998·1013·996·272·978·963·981·983·986·987·961·1,032《The Wasp Woman》·6《A Bucket of Blood(피드 미배포)》·"
    "1,035《Beast from Haunted Cave》·(Plan 9 진행 중) → 지속 20% 이상 편은 여전히 963~1,035 상한 구조. "
    "저녁 16편 = 2·2·13·5·2·2·2·6·1,021·970·1,089·970·1,034·1,035 → 최근 7편 970~1,089(규칙 35 유지). "
    "**지속 45% 이상은 Dementia 13(62.6%)·Wasp Woman(60.9%)·Kiss of Death(53.3%)·The Brain That Wouldn't Die(46.9%)** 4편. "
    "12/13 점심 《A Bucket of Blood》는 24시간 조회 6·Shorts 피드 0.0%로 '피드 미배포' — 콘텐츠(평균 시청 26초)는 정상이었다."
)

s["channelStats"] = {
    "subscribers": 47,
    "shorts": 40,
    "views28d": "3만",
    "watch28d": "50.8시간",
    "views48h": 3041,
}

d["meta"]["updated"] = "2026-12-14"
d["meta"]["updatedAt"] = (
    "2026.12.14 12:5x 기준 · 쇼츠 12/14 점심 《Plan 9 from Outer Space》 게시(집계 전) · "
    "12/13 점심 《A Bucket of Blood》 24시간 조회 6(Shorts 피드 0.0% = 피드 미배포) · "
    "12/13 저녁 《Beast from Haunted Cave》 18시간 1,035(계속 25.5%) · 구독자 47 · Shorts 40편"
)
d["today"]["label"] = (
    "12/14 (월) 12:54 — 점심 《Plan 9 from Outer Space (1959)》 게시(전체 공개) · "
    "12/13 점심 《A Bucket of Blood》 24시간 조회 6(Shorts 피드 0.0% = 피드 미배포) · "
    "12/13 저녁 《Beast from Haunted Cave》 18시간 1,035(계속 25.5% → 20~28% = 훅 구조 조정)"
)
note = d["today"]["perf"].get("note", "")
d["today"]["perf"]["note"] = (
    note + " · 쇼츠 12/14 점심 Plan 9 from Outer Space 게시(집계 전) / 12/13 점심 A Bucket of Blood "
    "24시간 조회 6(피드 0.0%, 피드 미배포) / 12/13 저녁 Beast from Haunted Cave 18시간 1,035(계속 25.5%)"
)

P.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok · items", len(items), "· videos", s["videos"])
