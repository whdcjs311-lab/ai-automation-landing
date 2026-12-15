#!/usr/bin/env python3
"""2026-12-15 17:30 쇼츠 발행분(The 39 Steps)과 직전 편 실측
(12/14 저녁 23시간 46분 · 12/15 점심 4시간 52분)을 허브 data.json 에 반영."""
import json
from pathlib import Path

P = Path(__file__).resolve().parent / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))
s = d["today"]["shorts"]

s["subscribers"] = 47
s["videos"] = 43

NEW = {
    "title": "그 여자가 내 방에서 칼에 찔려 죽었다 (The 39 Steps)",
    "views": 0,
    "retention": "—",
    "tag": ("12/15 17:5x 게시(스튜디오 표기 2026. 12. 15.) · 전체 공개 · 아동용 아님 · 저작권 검사 \"발견된 문제가 없습니다\" · "
            "게시 직후 조회 0(집계 전, 판정은 24시간 뒤) · CTA 댓글 1 · 고정은 전화 인증 안내 페이지가 열려 미완(태은님) · "
            "12/14 저녁 《The Brain Eaters》 23시간 46분 17.4% → **20% 미만 = 소재 축 교체**(1950~60년대 장르 공포·SF → 1930년대 스파이 미스터리/스릴러, 규칙 25) · "
            "43편과 중복 없는 작품(audit_films.py 42폴더 0건 + --check-src 0) · 히치콕 작품 첫 사용 · "
            "36초 6컷·나레이션 16.3초 45.3%·첫 문장 1.85초 · 스테레오 −14.0 LUFS/TP −2.1dBFS · "
            "상단 제목 '내 방에 여자가 죽었다 / 그 비밀이 날 살렸다' · 960×720 PD Mark 무워터마크 아이템(영어 원음 0:a:1 매핑)"),
    "postedAt": "2026-12-15 17:5x(스튜디오 표기)",
    "url": "https://youtube.com/shorts/l3Gywu9uhsA",
}

BRAIN = {
    "views": 469,
    "retention": "17.4%(계속 시청) · 이탈 82.6% · 유효 89(18.9%) · 평균 시청 0:08 · 시청 0.4시간 · 좋아요 0 · 23시간 46분",
    "tag": ("12/14 17:53 게시 · **23시간 46분(12/15 17:39) 조회 469 · 유효 89(18.9%) · 계속 시청 17.4%(이탈 82.6%) · "
            "평균 시청 0:08 · 시청 0.4시간 · 좋아요 0 · 순 시청자 0 · 유입 Shorts 피드 96.6%/검색 2.8%/기타 0.6%** → "
            "18시간 28분 값과 완전 동일(정체). **계속 시청 20% 미만 = 규칙 25 소재 축 교체**"),
}

IBL = {
    "views": 206,
    "retention": "16.0%(계속 시청) · 이탈 84.0% · 유효 34(16.5%) · 평균 시청 0:10 · 4시간 52분(잠정)",
    "tag": ("12/15 12:46 게시 · **4시간 52분(17:39) 조회 206 · 유효 34(16.5%) · 계속 시청 16.0% · 평균 시청 0:10 · "
            "시청 0.2시간 · 좋아요 0 · 유입 Shorts 피드 96.1%** → 배포는 정상인데 5시간 값이 통상(239~276)보다 낮다. "
            "규칙 12·35대로 24시간(12/16 12:46)에 최종 판정"),
}

items = s["items"]
items.insert(0, NEW)
for it in items:
    u = it.get("url", "")
    if u.endswith("6SCzMdsyJEA"):
        it.update(BRAIN)
    if u.endswith("JuTIh7nOzwM"):
        it.update(IBL)

day = [983, 998, 1013, 996, 272, 978, 963, 981, 983, 986, 987, 961, 1032, 6, 1031]
evening = [2, 2, 13, 5, 2, 2, 2, 6, 1021, 970, 1089, 970, 1034, 1035, 469]
s["slots"]["day"]["n"] = 16
s["slots"]["day"]["avg"] = round(sum(day) / len(day))
s["slots"]["evening"]["n"] = 15
s["slots"]["evening"]["avg"] = round(sum(evening) / len(evening))
s["slots"]["note"] = (
    "낮 16편 = 983·998·1013·996·272·978·963·981·983·986·987·961·1,032《The Wasp Woman》·"
    "6(A Bucket of Blood, 피드 미배포)·1,031《Plan 9》(23시간) → 지속 20% 이상 편이 961~1,032에 모이는 상한 구조 유지 "
    "(12/15 점심 《I Bury the Living》은 5시간 잠정 206·16.0%, 판정은 12/16 12:46). "
    "저녁 15편 = 2·2·13·5·2·2·2·6·1,021·970·1,089·970·1,034·1,035·469《The Brain Eaters》(23시간) → "
    "**12/14 저녁 17.4%로 장르 공포·SF 축이 24시간 기준 처음 끊겨 12/15 저녁부터 1930년대 스파이 스릴러로 소재 교체**(규칙 25). "
    "**지속 45% 이상은 Dementia 13(62.6%)·Wasp Woman(60.9%)·Kiss of Death(53.3%)·The Brain That Wouldn't Die(46.9%)** 4편."
)

s["channelStats"] = {
    "subscribers": 47,
    "shorts": 43,
    "views28d": "3.1만",
    "watch28d": "53.3시간",
    "views48h": 2744,
}

d["meta"]["updated"] = "2026-12-15"
d["meta"]["updatedAt"] = (
    "2026.12.15 17:5x 기준 · 쇼츠 12/15 저녁 《The 39 Steps (1935)》 게시(집계 전) · "
    "12/14 저녁 《The Brain Eaters》 23시간 46분 469(계속 17.4% → 소재 교체) · "
    "12/15 점심 《I Bury the Living》 4시간 52분 206(계속 16.0%, 잠정) · 구독자 47 · Shorts 43편"
)
d["today"]["label"] = (
    "12/15 (화) 17:5x — 저녁 《The 39 Steps (1935)》 게시(전체 공개, 소재 축 교체 첫 편) · "
    "12/14 저녁 《The Brain Eaters》 23시간 469(계속 17.4% → 20% 미만, 소재 교체) · "
    "12/15 점심 《I Bury the Living》 4시간 206(계속 16.0%, 잠정)"
)
note = d["today"]["perf"].get("note", "")
d["today"]["perf"]["note"] = (
    note + " · 쇼츠 12/15 저녁 The 39 Steps 게시(집계 전) / 12/14 저녁 The Brain Eaters 23시간 469"
           "(계속 17.4% → 소재 교체) / 12/15 점심 I Bury the Living 4시간 206(계속 16.0%, 잠정)"
)

P.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok · items", len(items), "· videos", s["videos"])
