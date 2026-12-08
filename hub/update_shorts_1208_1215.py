#!/usr/bin/env python3
"""12/08 12:15 편(Quicksand) 발행 기록을 hub/data.json 에 반영하고 내장 JSON을 동기화한다.

사용법: python3 hub/update_shorts_1208_1215.py [조회수] ["지속"] ["태그"]
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

VIDEO = {
    "title": "20달러 때문에 사장을 죽였습니다 (Quicksand)",
    "views": int(sys.argv[1]) if len(sys.argv) > 1 else 0,
    "retention": sys.argv[2] if len(sys.argv) > 2 else "진행 중",
    "tag": sys.argv[3] if len(sys.argv) > 3 else "",
    "postedAt": "2026-12-08 12:41",
    "url": "https://youtube.com/shorts/R3-woGWwvbs",
}

NOTE = (
    "12/08 12:41 게시 《Quicksand》(1950) — 36.0초·6컷·나레이션 8문장 15.3초(42.5%)·첫 문장 1.40초·−13.7 LUFS. "
    "상단 '20달러를 훔쳤다 / 그 돈이 사장을 죽였다', 위협 명사(죽였습니다) 제목·첫 문장 적용. "
    "마지막 나레이션 '사장은 살아 있었습니다'로 반전(그는 살인자가 아니었다). "
    "직전 편 실측: The Chase(12/07 12:52, 24시간) 978·계속 시청 27.2%·좋아요 1 → 20% 경계 통과(15시간 값과 같아 정체) / "
    "The Red House(12/07 17:54, 18시간 46분) 2·시청 0.0시간 → 하루 2편째 초기 노출 실패 유지."
)

d = json.load(open(HERE / "data.json"))
sh = d["today"]["shorts"]
sh["items"] = [VIDEO] + [i for i in sh["items"] if i.get("url") != VIDEO["url"]]
sh["videos"] = 28
sh["note"] = NOTE
sh["subscribers"] = 45
d["today"]["label"] = "12/08 (화) 쇼츠 12:41 《Quicksand》(1950) 1편 발행(낮 슬롯 본선) · 네이버 로그인 6일째"
d["meta"]["updatedAt"] = (
    "2026.12.08 12:4x 기준 · 쇼츠 12:41《Quicksand》(1950) 게시(36.0초·6컷·나레이션 42.5%·첫 문장 1.40초·−13.7 LUFS) · "
    "The Chase 24시간 978·계속 시청 27.2% · The Red House 2(18시간 46분·시청 0.0시간) · 구독자 45 · Shorts 28편"
)

open(HERE / "data.json", "w").write(json.dumps(d, ensure_ascii=False, indent=1))
print("data.json updated: shorts", len(sh["items"]), "items · videos", sh["videos"], "· views", VIDEO["views"])
