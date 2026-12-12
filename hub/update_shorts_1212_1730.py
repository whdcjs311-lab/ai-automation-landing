#!/usr/bin/env python3
"""2026-12-12 17:30(실제 게시 17:47) 쇼츠 발행분과 직전 편 실측(12/12 점심 4시간 50분 · 12/11 저녁 24시간)을 허브 data.json 에 반영."""
import json
from pathlib import Path

P = Path(__file__).resolve().parent / "data.json"
d = json.loads(P.read_text(encoding="utf-8"))
s = d["today"]["shorts"]

s["subscribers"] = 46
s["videos"] = 37

NEW = {
    "title": "한 번의 사고로 목만 남았습니다 (The Brain That Wouldn't Die)",
    "views": 0,
    "retention": "—",
    "tag": ("12/12 17:47 게시(스튜디오 표기) · 전체 공개 · 아동용 아님 · 저작권 검사 문제 없음 · "
            "게시 직후 조회 0·60분 조회 0·유입 데이터 불충분(집계 전, 판정은 24시간 뒤) · CTA 댓글 1 · 고정은 일회성 인증 대기(태은님) · "
            "12/11 저녁 《My Name Is Julia Ross》 24시간 계속 시청 18.0%(20% 미만) → 규칙 25대로 1940년대 누아르 밖 다른 시대·장르(1962 SF 공포)로 교체 · "
            "37편과 중복 없는 작품(audit_films.py 36폴더 0건 + --check-src 0) · "
            "36초 6컷·나레이션 19.0초 52.8%·첫 문장 1.69초 · −14.0 LUFS/TP −3.1dBFS · 상단 제목 '사고로 목만 남았다 / 그가 살린 건 목뿐이었다'"),
    "postedAt": "2026-12-12 17:47(스튜디오 표기)",
    "url": "https://youtube.com/shorts/vft5K09QMrw",
}

WW = {
    "views": 1033,
    "retention": "60.8%(계속 시청) · 시청 2.5시간 · 좋아요 2 · 4시간 50분(진행 중)",
    "tag": ("12/12 12:43 게시 · **4시간 50분(17:33) 1,033 · 계속 시청 60.8% · 시청 2.5시간 · 좋아요 2** → "
            "5시간 이내에 1,000을 넘긴 첫 편. 12/11 학습에서 지적한 '첫 컷 벌 얼굴 실루엣' 약점이 있었는데도 지속 60%대 → "
            "**1950~60년대 장르 공포 축이 통한다**는 근거. 24시간 판정은 12/13 12:43"),
}

MNJR = {
    "views": 519,
    "retention": "18.0%(계속 시청) · 이탈 82.0% · 시청 0.6시간 · 좋아요 1 · 평균 조회율 38%",
    "tag": ("12/11 17:51 게시 · **24시간(12/12 17:33, 23시간 42분) 519 · 계속 시청 18.0%(이탈 82.0%) · 시청 0.6시간 · "
            "좋아요 1 · 대시보드 평균 조회율 38%** → **20% 미만 확정 = 소재·서사 실패(규칙 25)** → 12/12 17:30 편은 다른 시대·장르로 교체"),
}

items = s["items"]
items.insert(0, NEW)
for it in items:
    u = it.get("url", "")
    if u.endswith("JjERSI5FXhs"):
        it.update(WW)
    if u.endswith("YW0Fs0z7hXk"):
        it.update(MNJR)

s["slots"]["day"]["n"] = 13
s["slots"]["day"]["avg"] = 933
s["slots"]["evening"]["n"] = 14
s["slots"]["evening"]["avg"] = 292
s["slots"]["note"] = (
    "낮 13편 = 983·998·1013·996·272·978·963·981·983·986·987·961·1,033(4시간 50분) → 상한 ~1,000을 5시간 이내에 넘긴 첫 편이 나왔다"
    "(《The Wasp Woman》 1,033 · 계속 시청 60.8%). 저녁 14편 = 2·2·13·5·2·2·2·6·1,021·970·1,089·970·(진행) → 최근 4편 970~1,089(규칙 35 유지). "
    "**지속 50%대 이상은 Dementia 13(62.6%)·Kiss of Death(53.3%)·Wasp Woman(60.8%, 5시간) 3편**이고 셋 다 '1인칭 고백 훅 + 결말 선공개 + 루프' 구조. "
    "12/12 17:30 《The Brain That Wouldn't Die》도 같은 구조를 유지하고 소재만 1962 SF 공포로 바꿔 붙였다."
)
s["channelStats"] = {
    "subscribers": 46,
    "shorts": 37,
    "views28d": "2.6만",
    "watch28d": "44.3시간",
    "views48h": 3444,
}

d["meta"]["updated"] = "2026-12-12"
d["meta"]["updatedAt"] = (
    "2026.12.12 17:5x 기준 · 쇼츠 12/12 저녁 《The Brain That Wouldn't Die》 게시(집계 전) · "
    "12/12 점심 《The Wasp Woman》 4시간 50분 1,033(계속 60.8%) · 12/11 저녁 《My Name Is Julia Ross》 24시간 519(계속 18.0%) · "
    "구독자 46 · Shorts 37편"
)
d["today"]["label"] = (
    "12/12 (토) 17:5x — 저녁 《The Brain That Wouldn't Die (1962)》 게시(전체 공개) · "
    "점심 《The Wasp Woman》 4시간 50분 1,033(계속 60.8%·채널 최고 수준) · 12/11 저녁 24시간 519(계속 18.0% → 소재 교체)"
)
note = d["today"]["perf"].get("note", "")
d["today"]["perf"]["note"] = (
    note + " · 쇼츠 12/12 저녁 The Brain That Wouldn't Die 게시(집계 전) / 12/12 점심 The Wasp Woman 4시간 50분 1,033(계속 60.8%, 좋아요 2) / "
    "12/11 저녁 My Name Is Julia Ross 24시간 519(계속 18.0%, 20% 미만 확정)"
)

P.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok · items", len(items), "· videos", s["videos"])
