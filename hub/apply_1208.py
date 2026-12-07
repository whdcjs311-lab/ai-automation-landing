#!/usr/bin/env python3
"""2026-12-08 04:0x 새벽 실측을 hub/data.json 에 반영한다(1회성 스크립트, 로그 대신 보관)."""
import json
from pathlib import Path

p = Path(__file__).resolve().parent / "data.json"
d = json.loads(p.read_text(encoding="utf-8"))

m = d["meta"]
m["updated"] = "2026-12-08"
m["updatedAt"] = (
    "2026.12.08 04:0x 기준 · 네이버 로그인 6일째(12/03~12/08) · 블로그 41건·이웃 117 유지 · "
    "클립 21개(0건) · 쇼츠 The Chase 978(지속 27.2%) / The Red House 2(피드 100.0%인데 조회 2) · "
    "구독자 45 · Shorts 27편 · 쿠팡 12/07 0클릭"
)
m["source"] = (
    "scheduled-actions/🧠-새벽-4시-1분-성과-분석-및-트렌드-업그레이드/notes.md(12회차) · "
    "YouTube Studio 실측(12/08 04:0x) · blog.naver.com 공개 프로필 · clip.naver.com 공개 프로필 · "
    "쿠팡 파트너스 기간별 리포트(12/07, 최근 업데이트 2026.12.07) · 네이버 브랜드 커넥트(nid.naver.com 로그인 화면) · "
    "키워드 스팟 공개 data.json(12/08 01:12 갱신)"
)

g = d["goal"]
g["note"] = (
    "월 100만~1,000만 원 목표 · 확정 수익 0원 · 선정 대기 5건(114,900원 상당) · 미선정 11건 · "
    "커넥트 38클릭(12/01분까지, 12/02~07분 미확인) · 쿠팡 12월 0클릭 0원"
)

ch = {c["name"]: c for c in d["channels"]}
ch["네이버 쇼핑 커넥트"]["state"] = "최근 확인 클릭 38 · 주문 0 · 예상 수익 0원 (12/01 집계분)"
ch["네이버 쇼핑 커넥트"]["note"] = (
    "네이버 로그인이 6일째(12/03~12/08) 차단되어 12/02~12/07분은 확인 불가 · 12/04~12/07 발행 0건이라 신규 노출도 없음 · "
    "로그인 복구 후 12/02~07 클릭을 한 번에 확인"
)
ch["쿠팡 파트너스"]["state"] = "12월 클릭 0 · 구매 0 · 수익 0원 (최근 업데이트 2026.12.07)"
ch["쿠팡 파트너스"]["note"] = (
    "12/07 일별 리포트 0클릭·0구매·0원 · 12월 누적 0 · 최근 30일 4클릭 0원(11월분) · "
    "최종 승인은 누계 1만 원 이상 조건 미충족 · 내 정보 MFA 재시도 금지"
)
ch["네이버 브랜드 커넥트"]["state"] = "5건 선정 대기(+언파 12/08 발표) · 11건 미선정 · 선정 0 (12/08 미로그인)"
ch["네이버 브랜드 커넥트"]["note"] = (
    "12/08 04:0x 브랜드 커넥트 → nid.naver.com 로그인 화면(12/03 이후 6일·16회 연속) · "
    "스콧해미쉬·포포(발표 12/03), 킬파프(12/04), 웨어룸(12/07), 언파(12/08) 결과 미확인 · "
    "태은님 로그인 1회 필요 · 제휴 수익 0원"
)
ch["무신사 체험단"]["note"] = "21건 응모 · 발표 12/1~12/3(앱 확인 필요) · 후기 12/4~12/18 · 11/26~12/08 13일 연속 Cloudflare 차단 · 12/03 실측값만 이월"

t = d["today"]
t["date"] = "2026-12-08"
t["label"] = "12/08 (화) 네이버 로그인 6일째 · 쇼츠 12:15 1편 본선(저녁 편은 결정 전 기록용) · 크리스마스 선물 검색 급상승 시작일"
t["blog"]["published"] = 0
t["blog"]["pending"] = 5
t["blog"]["note"] = (
    "12/04~12/07 4일 연속 0건(로그인 차단) · 공개 글 41건 유지(최신 12/03) · 이웃 117명 유지 · "
    "최신 글(12/03 크롭 숏패딩) 공감 4 · 댓글 1(0→+1) · 오늘 방문 0 / 전체 112(110→+2)"
)
t["clip"]["published"] = 0
t["clip"]["pending"] = 3
t["clip"]["note"] = "12/04~12/07 19:30 3건×4일 누락(로그인 차단) · 콘텐츠 21개 유지 · 팔로워 0"
c = t["clicks"]
c["checkedAt"] = "2026-12-08 04:0x · 커넥트 12/01분까지(12/02~07 미확인) · 쿠팡 12/07 일별 0클릭 확정"
c["diagnosis"] = (
    "클릭 38 정체 · 주문 0 · 수익 0원. 12/04~12/07 발행이 0건이라 노출 자체가 없었음(로그인 차단) · "
    "쿠팡 12월 누적 0클릭 · 수익이 나야 정산 계좌 등록 창구가 열림"
)

pf = t["perf"]
pf["date"] = "2026-12-07"
pf["blogLikes"] = 4
pf["blogComments"] = 1
pf["followers"] = 117
pf["aiBriefing"] = "관리자 통계 미확인(네이버 로그인 차단 6일째)"
pf["inflow"] = "관리자 통계 미확인(로그인 차단)"
pf["note"] = (
    "12/07 글 41건 유지(발행 0, 5일 연속) · 이웃 117명 유지 · 오늘 방문 0/전체 112 · 최신 글 공감 4·댓글 1 · "
    "클립 21개 유지 · 쇼츠 The Chase 978(지속 27.2%·피드 96.6%) / The Red House 2(피드 100.0%) · "
    "조회·유입은 로그인 차단으로 미확인"
)

sh = t["shorts"]
sh["subscribers"] = 45
sh["videos"] = 27
sh["stats28"] = "28일 조회 1.9만 · 시청 32.6시간 · 48시간 1,976 · 구독자 +4 · 총 구독자 45 · Shorts 27편 (12/08 04:0x)"
sh["items"] = [
    {"title": "날 키운 아버지가 엄마를 죽였다 (The Red House)", "views": 2, "retention": "100%(2명)",
     "tag": "12/07 17:54 게시 · 10시간 · 조회 2 · 도달범위 Shorts 피드 100.0% → 피드에는 올라갔는데 노출이 2건 · 좋아요 0 · 시청 0.0시간 · 첫 문장 1.35초",
     "postedAt": "2026-12-07 17:54", "url": "https://youtube.com/shorts/Wa0afhz-McA"},
    {"title": "범인은 내 뒷자리에 타고 있었다 (The Chase)", "views": 978, "retention": "27.2%(계속 시청)",
     "tag": "12/07 12:52 게시 · 15시간 · 조회 978 · 계속 시청 27.2%(이탈 72.8%) · 좋아요 1 · 시청 1.3시간 · 유입 Shorts 피드 96.6% → 낮 슬롯 정상 · 20% 경계 통과",
     "postedAt": "2026-12-07 12:52", "url": "https://youtube.com/shorts/eXVkGT3-Wf8"},
    {"title": "아내가 보낸 남자가 날 죽이려 했다 (Impact)", "views": 2, "retention": "100%(2명)",
     "tag": "12/06 17:52 게시 · 34시간 · 조회 2 · 유입 기타 YouTube 기능 100.0% / Shorts 피드 0.0% · 좋아요 0",
     "postedAt": "2026-12-06 17:52", "url": "https://youtube.com/shorts/JO5910CSXac"},
    {"title": "날 죽이려는 백작이 사냥감을 풀어줬다 (The Most Dangerous Game)", "views": 978, "retention": "19.8%(계속 시청)",
     "tag": "12/06 12:49 게시 · 39시간 · 조회 978(990 → 집계 조정) · 계속 시청 19.8% · 좋아요 3 · 유입 Shorts 피드 96.8% → 20% 경계 아래에서 1,000 정체",
     "postedAt": "2026-12-06 12:49", "url": "https://youtube.com/shorts/LpZBTutexss"},
    {"title": "입양한 딸을 잃은 밤, 전화가 왔다 (Penny Serenade)", "views": 272, "retention": "16.0%(계속 시청)",
     "tag": "12/05 12:29 게시 · 64시간+ · 조회 272 · 계속 시청 16.0% · 유입 Shorts 피드 95.0% → 배포 정상·지속 실패",
     "postedAt": "2026-12-05 12:29", "url": "https://youtube.com/shorts/tpuMiJ8b3c0"},
    {"title": "차에 태운 남자가 우리를 죽이려 했다 (The Hitch-Hiker)", "views": 2, "retention": "100%(2명)",
     "tag": "12/05 17:46 게시 · 58시간 · 조회 2 · 유입 YouTube 검색 50.0%/기타 YouTube 기능 50.0%",
     "postedAt": "2026-12-05 17:46", "url": "https://youtube.com/shorts/xN0Voq7Zwjw"},
    {"title": "경찰을 죽인 남자는 하수도에서 죽었다 (He Walked by Night)", "views": 2, "retention": "100%(2명)",
     "tag": "12/04 17:56 게시 · 82시간 · 조회 2 · 피드 0.0%",
     "postedAt": "2026-12-04 17:56", "url": "https://youtube.com/shorts/AJWXkjGdHpk"},
    {"title": "남편을 죽인 여자, 발코니에서 떨어졌다 (Too Late for Tears)", "views": 996, "retention": "29.1%(계속 시청)",
     "tag": "12/04 12:36 게시 · 4일 · 조회 996 · 계속 시청 29.1% · 유입 Shorts 피드 97.2% → 낮 슬롯 정상",
     "postedAt": "2026-12-04 12:15", "url": "https://youtube.com/shorts/vD5dMFX1yC4"},
    {"title": "대통령을 쏘려고 창문을 잡았는데 (Suddenly)", "views": 1013, "retention": "36.2%",
     "tag": "12/03 12:34 · 5일 · 조회 1,013 · 계속 시청 36.2% · 유입 Shorts 피드 97.3% → 채널 최고 지속",
     "postedAt": "2026-12-03 12:35", "url": "https://youtube.com/shorts/6SKzNlXGCeQ"},
    {"title": "날 죽인 범인은 사건을 맡은 형사였다 (The Bat)", "views": 5, "retention": "50%(2명)",
     "tag": "12/03 18:41 · 5일 · 조회 5 · 피드 0", "postedAt": "2026-12-03 18:41", "url": "https://youtube.com/shorts/dRohWcl_eNU"},
    {"title": "남편을 찾아준 남자가 남편을 죽이러 왔다 (Woman on the Run)", "views": 13, "retention": "—",
     "tag": "12/02 18:37 · 6일 · 유입 직접 입력 100% = Shorts 피드 0", "postedAt": "2026-12-02 18:37", "url": "https://youtube.com/shorts/U6IHtwGLkFk"},
    {"title": "죽으러 간 남자의 이름은 신문이 지어냈다 (Meet John Doe)", "views": 998, "retention": "33.8%(계속 23.8%)",
     "tag": "12/02 12:52 · 6일 · 평균 조회율 33.8% · Shorts 피드 97% → 배포 정상", "postedAt": "2026-12-02 12:52", "url": "https://youtube.com/shorts/6TwymOsvXcE"},
    {"title": "남편 손에 총을 쥐여 준 여자 (The Strange Love of Martha Ivers)", "views": 2, "retention": "—",
     "tag": "12/01 18:55 · 7일 · 조회 2 · 피드 0", "postedAt": "2026-12-01 18:55", "url": ""},
    {"title": "부하에게 폭탄을 준 보스 (The Big Combo)", "views": 2, "retention": "—",
     "tag": "12/01 21:56 · 7일 · 조회 2 · 피드 0", "postedAt": "2026-12-01 21:56", "url": ""},
    {"title": "얼굴이 똑같은 의사를 죽였다 (Hollow Triumph)", "views": 983, "retention": "40%(계속 21.1%)",
     "tag": "12/01 12:15 · 7일 · 배포 정상", "postedAt": "2026-12-01 12:15", "url": "https://youtube.com/shorts/16-rfMOF7kw"},
    {"title": "딸을 잃은 집에 간 며느리 (Dementia 13)", "views": 1322, "retention": "62.6%",
     "tag": "11/30 18:50 · 8일 · 역대 최고 지속(저녁 슬롯에서 유일하게 터진 편)", "postedAt": "2026-11-30 18:50", "url": "https://youtube.com/shorts/taxC3te1Icw"},
    {"title": "그 화분이 직원을 먹었다 (The Little Shop of Horrors)", "views": 985, "retention": "—",
     "tag": "11/30 · 8일 · 하루 3편 올린 날에도 정상 배포", "postedAt": "2026-11-30", "url": ""},
    {"title": "혼자 살아남았는데 괴물이라 불렸다 (The Last Man on Earth)", "views": 929, "retention": "—",
     "tag": "11/30 · 8일", "postedAt": "2026-11-30", "url": ""},
    {"title": "물에서 걸어 나온 여자 (Carnival of Souls)", "views": 1279, "retention": "—",
     "tag": "11/29 · 9일", "postedAt": "2026-11-29", "url": ""},
    {"title": "밤새 좀비를 막아낸 남자를 아침에 사람이 쏘았다 (Night of the Living Dead)", "views": 1185, "retention": "—",
     "tag": "11/29 · 9일", "postedAt": "2026-11-29", "url": ""},
    {"title": "제 살인을 신고하러 경찰서에 갔다 (D.O.A.)", "views": 1189, "retention": "—",
     "tag": "11/29 · 9일", "postedAt": "2026-11-29", "url": ""},
    {"title": "히치하이커가 탄 차의 운전자는 밤에 죽었다 (Detour)", "views": 1152, "retention": "—",
     "tag": "11/28 · 10일", "postedAt": "2026-11-28", "url": ""},
    {"title": "여자를 죽인 건 25년 사원 (Scarlet Street)", "views": 1203, "retention": "—",
     "tag": "11/28 · 10일", "postedAt": "2026-11-28", "url": ""},
    {"title": "은행털이범 셋을 부린 건 경찰이었다 (Kansas City Confidential)", "views": 687, "retention": "—",
     "tag": "11/27 · 11일 · 하루 4편 중 최저", "postedAt": "2026-11-27", "url": ""},
    {"title": "아내가 준비한 건 남편의 장례식이었다 (House on Haunted Hill)", "views": 1268, "retention": "—",
     "tag": "11/27 · 11일", "postedAt": "2026-11-27", "url": ""},
    {"title": "남편의 장례식에 살인자 셋이 왔다 (Charade)", "views": 1221, "retention": "—",
     "tag": "11/27 · 11일", "postedAt": "2026-11-27", "url": ""},
    {"title": "존경받던 선생님은 전범이었다 (The Stranger)", "views": 1254, "retention": "—",
     "tag": "11/27 · 11일", "postedAt": "2026-11-27", "url": ""},
]
sh["slots"] = {
    "day": {"n": 7, "avg": 888, "label": "12시대(12:15~12:52)"},
    "evening": {"n": 9, "avg": 150, "label": "17~21시(11/30~12/07)"},
    "eveningSince1201": {"n": 8, "avg": 4},
    "note": "12/01 이후 저녁 8편은 2·2·13·5·2·2·2·2회. 11/30 18:50 《Dementia 13》만 1,322회로 예외. 12/07 17:54는 피드 100.0%였는데도 2회 → 시간대보다 '하루 2편째의 초기 노출' 문제로 본다.",
}
sh["note"] = (
    "12/07 두 편 실측: 《The Chase》 978·계속 시청 27.2%·피드 96.6%(20% 경계 통과, 소재 교체 없이 훅 구조만 조정) / "
    "《The Red House》 17:54 게시·조회 2·피드 100.0% → '18시 이후는 피드 0' 가설이 이 편에서 깨졌다. "
    "12/08은 12:15 1편을 본선으로 두고, 저녁 편은 태은님 슬롯 결정 전까지 기록용."
)

t["tasks"] = [
    {"id": "blog1208", "t": "블로그 5건 발행 (12/08 화요일)", "state": "대기",
     "note": "네이버 로그인 복구가 선행 조건. 축: ① 크리스마스 선물 검색이 오늘(12/8)부터 급상승 ② 11번가 E쿠폰 메가데이×뚜레쥬르 케이크 e쿠폰(오늘 19시 LIVE11·23% 2만9,000원대·모바일금액권 20%) ③ 롯데온 퍼스트앱더블데이 마지막 날 ④ 아세페 12/22·신세계몰 12/13·유니클로 12/10 ⑤ 핫이슈는 시그널2 첫 방송·전도연 골든글로브 후보(공식 수치만)"},
    {"id": "clip1208", "t": "클립 19:30 3건(21→24)", "state": "대기",
     "note": "규칙 29: 할인율 40% 이상 + 리뷰 500건 이상, 10만 원 이상 고가는 할인율 25% 예외 · 12/04~07 누락 12건은 회복 후 순차 보충"},
    {"id": "shorts1208", "t": "쇼츠 12:15 1편 본선", "state": "대기",
     "note": "12/07 낮 편 27.2%로 20% 경계 통과 → 위협 축 유지, 훅 구조만 조정 · 저녁 편은 17:54 피드 100%·조회 2로 시간대 가설 종료 · 1일 1편 집중은 태은님 결정"},
    {"id": "naver-login", "t": "네이버 로그인 차단 해제 (6일째·16회 연속)", "state": "대기",
     "note": "12/08 04:0x brandconnect → nid.naver.com 로그인 화면 · 비밀번호·캡차·QR 시도 금지 · 태은님 세션에서 직접 로그인 필요 · 복구 즉시 12/02~07 커넥트 클릭과 브랜드 커넥트 5건(웨어룸 12/07·언파 12/08) 확인"},
    {"id": "brand1208", "t": "브랜드 커넥트 5건 결과 확인 (언파 12/08 발표)", "state": "대기",
     "note": "로그인 필요 · 스콧해미쉬·포포(12/03)·킬파프(12/04)·웨어룸(12/07)·언파(12/08) · 선정 시 웨어룸 제출 12/13, 언파 제출 12/14~20"},
    {"id": "barter1208", "t": "품앗이 10곳 (서이추 8곳 공감·댓글 우선)", "state": "대기",
     "note": "네이버 로그인 차단으로 6일 연속 미실행"},
    {"id": "newtrials1208", "t": "신규 체험단 가입·신청 (포포몬·리뷰노트·포블로그)", "state": "승인 대기",
     "note": "창원 술집 5만원+1만P(0/3)·명동닭튀김 3만원(0/10·12/09 마감)·룬썸헤어 5만원(0.2배·12/09 마감)·카페 루마카·언노운컴퍼니즈카페·덕수파스타(0.6배) · 가입 승인만 나면 신청 가능"},
]

t["engage"]["note"] = "12/08 새벽 품앗이 미실행 — 네이버 로그인 차단 6일째(nid.naver.com 로그인 화면) · 시도 금지 상태라 기록만"
t["barter"]["note"] = "12/08 새벽 미실행(로그인 6일째) · 재개 시 12/03 서이추 10곳 중 공감·댓글 대기 8곳 → 신규 10곳"

# 최상위 tasks(허브가 읽는 루트)도 같이 맞춘다 — 12/06에 이 값이 어긋나 대시보드가 옛 할 일을 보여줬다.
d["tasks"] = [dict(x) for x in t["tasks"]]
d["engage"] = dict(t["engage"])
d["barter"] = dict(t["barter"])

p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("data.json 갱신 완료 · tasks", len(d["tasks"]), "· shorts items", len(sh["items"]))
