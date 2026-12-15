#!/usr/bin/env python3
"""2026-12-15 12:15 쇼츠 발행분(I Bury the Living)과 직전 편 실측
(12/14 점심 23시간 25분 · 12/14 저녁 18시간 28분)을 허브 data.json 에 반영."""
import json
from pathlib import Path

P = Path(__file__).resolve().parent / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))
s = d["today"]["shorts"]

s["subscribers"] = 47
s["videos"] = 42

NEW = {
    "title": "내가 꽂은 핀 하나에 그가 죽었다 (I Bury the Living)",
    "views": 0,
    "retention": "—",
    "tag": ("12/15 12:4x 게시(스튜디오 표기 2026. 12. 15.) · 전체 공개 · 아동용 아님 · 저작권 검사 \"발견된 문제가 없습니다\" · "
            "게시 직후 조회 0(집계 전, 판정은 24시간 뒤) · CTA 댓글 1 · 고정은 일회성 계정 인증 대기(태은님) · "
            "12/14 점심 《Plan 9》 23시간 23.4%(20~28%) → 소재 축(1950~60년대 장르 공포·SF) 유지 + 훅 구조 조정(규칙 25) · "
            "42편과 중복 없는 작품(audit_films.py 41폴더 0건 + --check-src 0) · 앨버트 밴드·리처드 분 작품 첫 사용 · "
            "36초 6컷·나레이션 18.5초 51.4%·첫 문장 1.75초 · 스테레오 −14.0 LUFS/TP −2.4dBFS · "
            "상단 제목 '핀 하나를 꽂았다 / 그 밤에 그가 죽었다' · 1460×1080 PD Mark 아이템, 오디오 단일 모노 트랙"),
    "postedAt": "2026-12-15 12:4x(스튜디오 표기)",
    "url": "https://youtube.com/shorts/JuTIh7nOzwM",
}

PLAN9 = {
    "views": 1031,
    "retention": "23.4%(계속 시청) · 이탈 76.6% · 유효 246(23.9%) · 평균 시청 0:11/0:37(30%) · 시청 1.2시간 · 좋아요 1 · 23시간 25분",
    "tag": ("12/14 12:56 게시 · **23시간 25분(12/15 12:21) 조회 1,031 · 유효 246(23.9%) · 계속 시청 23.4%(이탈 76.6%) · "
            "평균 시청 0:11 · 좋아요 1 · 순 시청자 240 · 유입 Shorts 피드 97.7%/검색 1.5%/기타 0.9%** → "
            "20~28% 구간 = 소재 축 유지·훅 구조 조정(규칙 25). 4시간 41분 값(1,002·23.6%)과 사실상 동일 · 24시간 확정값은 12/15 12:56"),
}

BRAIN = {
    "views": 469,
    "retention": "17.4%(계속 시청) · 이탈 82.6% · 유효 89(19.0%) · 평균 시청 0:08 · 좋아요 0 · 18시간 28분(잠정)",
    "tag": ("12/14 17:53 게시 · **18시간 28분(12/15 12:21) 조회 469 · 유효 89(19.0%) · 계속 시청 17.4%(이탈 82.6%) · "
            "평균 시청 0:08 · 좋아요 0 · 순 시청자 0 · 유입 Shorts 피드 96.6%/검색 2.8%/기타 0.6%** → 24시간 전 값이라 잠정 기록만(규칙 12·35). "
            "24시간 판정은 12/15 17:53, 20% 아래로 확정되면 다음 저녁 편에서 소재 교체"),
}

items = s["items"]
items.insert(0, NEW)
for it in items:
    u = it.get("url", "")
    if u.endswith("-nHBTRqhbT0"):
        it.update(PLAN9)
    if u.endswith("6SCzMdsyJEA"):
        it.update(BRAIN)

day = [983, 998, 1013, 996, 272, 978, 963, 981, 983, 986, 987, 961, 1032, 6, 1031]
evening = [2, 2, 13, 5, 2, 2, 2, 6, 1021, 970, 1089, 970, 1034, 1035, 469]
s["slots"]["day"]["n"] = 16
s["slots"]["day"]["avg"] = round(sum(day) / len(day))
s["slots"]["evening"]["n"] = 15
s["slots"]["evening"]["avg"] = round(sum(evening) / len(evening))
s["slots"]["note"] = (
    "낮 16편 = 983·998·1013·996·272·978·963·981·983·986·987·961·1,032《The Wasp Woman》·"
    "6(A Bucket of Blood, 피드 미배포)·1,031《Plan 9》(23시간) → 지속 20% 이상 편이 961~1,032에 모이는 상한 구조 유지. "
    "저녁 15편 = 2·2·13·5·2·2·2·6·1,021·970·1,089·970·1,034《The Brain That Wouldn't Die》·1,035《Beast from Haunted Cave》·"
    "469《The Brain Eaters》(18시간) → 최근 7편 970~1,089로 규칙 35(저녁도 정상 배포) 유지. "
    "**지속 45% 이상은 Dementia 13(62.6%)·Wasp Woman(60.9%)·Kiss of Death(53.3%)·The Brain That Wouldn't Die(46.9%)** 4편."
)

s["channelStats"] = {
    "subscribers": 47,
    "shorts": 42,
    "views28d": "3.1만",
    "watch28d": "53.3시간",
    "views48h": 2540,
}

d["meta"]["updated"] = "2026-12-15"
d["meta"]["updatedAt"] = (
    "2026.12.15 12:5x 기준 · 쇼츠 12/15 점심 《I Bury the Living》 게시(집계 전) · "
    "12/14 점심 《Plan 9》 23시간 25분 1,031(계속 23.4%) · 12/14 저녁 《The Brain Eaters》 18시간 469(계속 17.4%) · "
    "구독자 47 · Shorts 42편"
)
d["today"]["label"] = (
    "12/15 (화) 12:4x — 점심 《I Bury the Living (1958)》 게시(전체 공개) · "
    "12/14 점심 《Plan 9》 23시간 1,031(계속 23.4% → 장르 공포·SF 축 유지) · "
    "12/14 저녁 《The Brain Eaters》 18시간 469(계속 17.4%, 잠정)"
)
note = d["today"]["perf"].get("note", "")
d["today"]["perf"]["note"] = (
    note + " · 쇼츠 12/15 점심 I Bury the Living 게시(집계 전) / 12/14 점심 Plan 9 23시간 1,031"
           "(계속 23.4%) / 12/14 저녁 The Brain Eaters 18시간 469(계속 17.4%, 잠정)"
)

P.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok · items", len(items), "· videos", s["videos"])
