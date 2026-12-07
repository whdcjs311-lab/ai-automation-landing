#!/usr/bin/env python3
"""12/07 17:30 편(The Red House) 발행 기록을 hub/data.json + hub/index.html 에 반영."""
import json
import re
import sys

VIDEO = {
    "title": "날 키운 아버지가 엄마를 죽였다 (The Red House)",
    "views": int(sys.argv[1]) if len(sys.argv) > 1 else 0,
    "retention": sys.argv[2] if len(sys.argv) > 2 else "진행 중",
    "tag": sys.argv[3] if len(sys.argv) > 3 else "",
    "postedAt": "2026-12-07 17:57",
    "url": "https://youtube.com/shorts/Wa0afhz-McA",
}

NOTE = (
    "12/07 17:57 게시 《The Red House》(1947) — 36.0초·6컷·나레이션 8문장 18.0초(50.0%)·첫 문장 1.35초·−14.0 LUFS. "
    "상단 '딸로 키운 남자 / 그가 엄마를 죽였다', 위협 명사(죽였다) 제목·첫 문장 적용. "
    "직전 편 실측: The Chase(12/07 12:53, 5시간) 조회 426·평균 조회율 32.8%·좋아요 1 → 낮 슬롯 정상 / "
    "The Most Dangerous Game 991·좋아요 3 / Impact(12/06 17:52) 조회 2 → 저녁 슬롯 연속 피드 0. "
    "17:30 편은 태은님 슬롯 결정 전까지 실험용."
)

d = json.load(open("hub/data.json"))
sh = d["today"]["shorts"]
sh["items"] = [VIDEO] + [i for i in sh["items"] if i.get("url") != VIDEO["url"]]
sh["videos"] = 27
sh["note"] = NOTE
sh["subscribers"] = 45
d["today"]["label"] = "12/07 (월) 쇼츠 2편 발행(12:53 The Chase · 17:57 The Red House) · 17:30 슬롯"
d["meta"]["updatedAt"] = (
    "2026.12.07 18:4x 기준 · 쇼츠 17:57《The Red House》(1947) 게시(36.0초·6컷·나레이션 50.0%·첫 문장 1.35초·−14.0 LUFS) · "
    "The Chase 5시간 조회 426·평균 조회율 32.8% · MDG 991 · Impact 2(저녁 연속 피드 0) · 구독자 45 · Shorts 27편"
)

open("hub/data.json", "w").write(json.dumps(d, ensure_ascii=False, indent=1))

h = open("hub/index.html").read()
blob = json.dumps(d, ensure_ascii=False, separators=(",", ":"))
h2 = re.sub(r'(<script id="data" type="application/json">).*?(</script>)',
            lambda m: m.group(1) + blob + m.group(2), h, count=1, flags=re.S)
assert h2 != h
open("hub/index.html", "w").write(h2)
print("hub updated: shorts", len(sh["items"]), "items · videos", sh["videos"], "· views", VIDEO["views"])
