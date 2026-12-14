#!/usr/bin/env python3
"""2026-12-14 17:30 쇼츠 발행분(The Brain Eaters)과 직전 편 실측
(12/13 저녁 23시간 38분 · 12/14 점심 4시간 41분)을 허브 data.json 에 반영."""
import json
from pathlib import Path

P = Path(__file__).resolve().parent / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))
s = d["today"]["shorts"]

s["subscribers"] = 47
s["videos"] = 41

NEW = {
    "title": "내가 구하러 간 여자가 날 쐈다 (The Brain Eaters)",
    "views": 0,
    "retention": "—",
    "tag": ("12/14 17:5x 게시(스튜디오 표기 2026. 12. 14.) · 전체 공개 · 아동용 아님 · 저작권 검사 \"발견된 문제가 없습니다\" · "
            "게시 직후 조회 0(집계 전, 판정은 24시간 뒤) · CTA 댓글 1 · 고정은 일회성 계정 인증 대기(태은님) · "
            "12/13 저녁 《Beast from Haunted Cave》 23시간 25.5%(20~28%) → 소재 축(1950~60년대 장르 공포·SF) 유지 + 훅 구조 조정(규칙 25) · "
            "41편과 중복 없는 작품(audit_films.py 40폴더 0건 + --check-src 0) · 브루노 베소타 작품 첫 사용 · "
            "36초 6컷·나레이션 19.2초 53.3%·첫 문장 1.71초 · 스테레오 −13.8 LUFS/TP −2.8dBFS · "
            "상단 제목 '목덜미에 붙은 벌레 / 그 벌레가 날 죽였다' · 1280×720 PD Mark 아이템, 오디오 단일 트랙"),
    "postedAt": "2026-12-14 17:52(스튜디오 표기)",
    "url": "https://youtube.com/shorts/6SCzMdsyJEA",
}

PLAN9 = {
    "views": 1002,
    "retention": "23.6%(계속 시청) · 이탈 76.4% · 유효 244(24.4%) · 평균 시청 0:11/0:37 · 시청 1.1시간 · 좋아요 1 · 4시간 41분",
    "tag": ("12/14 12:56 게시 · **4시간 41분(12/14 17:37) 조회 1,002 · 유효 244(24.4%) · 계속 시청 23.6% · 평균 시청 0:11 · "
            "좋아요 1 · 유입 Shorts 피드 97.9%(검색 1.4%)** → 4시간 만에 1,000 돌파로 배포 정상. 24시간 전 값이라 잠정 기록만(규칙 12·35). "
            "24시간 판정은 12/15 12:56"),
}

BFHC = {
    "views": 1035,
    "retention": "25.5%(계속 시청) · 이탈 74.5% · 유효 272(26.3%) · 평균 시청 0:12/0:37 · 시청 1.3시간 · 좋아요 0 · 구독자 +0 · 23시간 38분",
    "tag": ("12/13 17:59 게시 · **23시간 38분(12/14 17:37) 조회 1,035 · 유효 272(26.3%) · 계속 시청 25.5%(이탈 74.5%) · "
            "평균 시청 0:12/0:37 · 시청 1.3시간 · 좋아요 0 · 구독자 +0 · 유입 Shorts 피드 96.8%/검색 1.6%/기타 1.6%** → "
            "20~28% 구간 = 소재 축 유지·훅 구조 조정(규칙 25). 18시간 값(1,035 · 25.5%)과 동일"),
}

BOB = {
    "views": 6,
    "retention": "100%(표본 3명, 판정 불가) · 시청 0.0시간 · 24시간(23시간 43분)",
    "tag": ("12/13 12:38 게시 · **24시간(12/14 12:21) 조회 6 · 유효 3 · 평균 시청 0:26/0:36 · 시청 0.0시간 · 좋아요 0 · "
            "유입 YouTube 검색 66.7%/기타 YouTube 기능 33.3%/**Shorts 피드 0.0%** · 60분 조회수 0** → 공개·제한 없음인데 "
            "피드에 배포되지 않은 '노출 실패' 편(12:15 슬롯 이례). 표본 3명이라 지속은 소재 판정 근거로 쓰지 않음(규칙 30·35)"),
}

items = s["items"]
items.insert(0, NEW)
for it in items:
    u = it.get("url", "")
    if u.endswith("-nHBTRqhbT0"):
        it.update(PLAN9)
    if u.endswith("UZNUyKxVQvs"):
        it.update(BFHC)
    if u.endswith("cyBMSsUAUmU"):
        it.update(BOB)

day = [983, 998, 1013, 996, 272, 978, 963, 981, 983, 986, 987, 961, 1032, 6, 1004]
evening = [2, 2, 13, 5, 2, 2, 2, 6, 1021, 970, 1089, 970, 1034, 1035]
s["slots"]["day"]["n"] = len(day) + 1  # 12/14 저녁 진행 중 포함
s["slots"]["day"]["avg"] = round(sum(day) / len(day))
s["slots"]["evening"]["n"] = len(evening) + 1
s["slots"]["evening"]["avg"] = round(sum(evening) / len(evening))
s["slots"]["note"] = (
    "낮 16편 = 983·998·1013·996·272·978·963·981·983·986·987·961·1,032《The Wasp Woman》·"
    "6(A Bucket of Blood 24h, 피드 미배포)·1,004《Plan 9》(진행 중) → 지속 20% 이상 편이 961~1,032에 모이는 상한 구조 유지. "
    "저녁 16편 = 2·2·13·5·2·2·2·6·1,021·970·1,089·970·1,034《The Brain That Wouldn't Die》·1,035《Beast from Haunted Cave》·"
    "(12/14 저녁 진행 중) → 최근 7편 970~1,089로 규칙 35(저녁도 정상 배포) 유지. "
    "**지속 45% 이상은 Dementia 13(62.6%)·Wasp Woman(60.9%)·Kiss of Death(53.3%)·The Brain That Wouldn't Die(46.9%)** 4편."
)

s["channelStats"] = {
    "subscribers": 47,
    "shorts": 41,
    "views28d": "2.9만",
    "watch28d": "50.8시간",
    "views48h": 3032,
}

d["meta"]["updated"] = "2026-12-14"
d["meta"]["updatedAt"] = (
    "2026.12.14 17:5x 기준 · 쇼츠 12/14 저녁 《The Brain Eaters》 게시(집계 전) · "
    "12/13 저녁 《Beast from Haunted Cave》 23시간 1,035(계속 25.5%) · "
    "12/14 점심 《Plan 9》 4시간 41분 1,002(계속 23.6%) · 12/13 점심 《A Bucket of Blood》 24시간 조회 6(피드 미배포) · "
    "구독자 47 · Shorts 41편"
)
d["today"]["label"] = (
    "12/14 (월) 17:5x — 저녁 《The Brain Eaters (1958)》 게시(전체 공개) · "
    "12/13 저녁 《Beast from Haunted Cave》 23시간 1,035(계속 25.5% → 장르 공포·SF 축 유지) · "
    "12/14 점심 《Plan 9》 4시간 41분 1,002(계속 23.6%, 배포 정상)"
)
note = d["today"]["perf"].get("note", "")
d["today"]["perf"]["note"] = (
    note + " · 쇼츠 12/14 저녁 The Brain Eaters 게시(집계 전) / 12/13 저녁 Beast from Haunted Cave 23시간 1,035"
           "(계속 25.5%) / 12/14 점심 Plan 9 4시간 41분 1,002(계속 23.6%) / 12/13 점심 A Bucket of Blood 24시간 조회 6(피드 미배포)"
)

P.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok · items", len(items), "· videos", s["videos"])
