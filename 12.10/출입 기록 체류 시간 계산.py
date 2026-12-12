# ■ 문제  출입 기록으로 체류 시간을 구하고, 구역별 최대 체류 시간을 넘은 건과 퇴장 기록이 없는 건을 찾아라.
# ■ 데이터  data/access_log.csv (시각, 사번, 구역, 방향 IN/OUT, 헬멧, 조끼)
#           data/config.json 의 zones → max_stay_min
# ■ 만들 함수
#    ① to_time("08:30") → 2026-12-03 08:30 datetime
#    ② calc_stays(rows) → (체류 목록, 아직 안 나간 목록)
#       (사번, 구역)을 키로 IN 시각을 기억해 두었다가 OUT이 오면 짝짓기
# ■ 출력 예 (일부)
#      W001 A구역 07:58~08:30 32분  ← 초과 (기준 30분)
#    체류 초과: 6 건
#    퇴장 기록 없음: [{'사번': 'W003', '구역': 'D구역', '입장': '11:05'}, ...]
#
# [힌트] 막히면 하나씩 보세요
#   • inside = {} 에 (사번, 구역) 튜플을 키로 IN 시각 저장
#   • OUT이 오면 inside.pop(key)로 꺼내면서 지운다
#   • 분 = (퇴장 - 입장).total_seconds() // 60
#   • 반복이 끝나고 inside에 남은 것 = 퇴장 기록 없음
#   • 기준 → config["zones"][구역]["max_stay_min"]

import csv, json
from datetime import datetime
ACCESS = "data/access_log.csv"
CONFIG = "data/config.json"

# 여기에 코드를 작성하세요

import csv, json
from datetime import datetime

ACCESS = "data/access_log.csv"
CONFIG = "data/config.json"

# ① 시각 문자열("08:30")을 기준 날짜가 포함된 datetime 객체로 변환
def to_time(t_str):
    return datetime.strptime("2026-12-03 " + t_str, "%Y-%m-%d %H:%M")

# ② 출입 기록 리스트를 받아 (체류 완료 목록, 퇴장 기록 없는 목록) 반환
def calc_stays(rows):
    inside = {}
    stays = []

    for r in rows:
        key = (r["사번"], r["구역"])
        if r["방향"] == "IN":
            inside[key] = r["시각"]
        elif r["방향"] == "OUT" and key in inside:
            in_t = inside.pop(key)
            mins = int((to_time(r["시각"]) - to_time(in_t)).total_seconds() // 60)
            stays.append({
                "사번": r["사번"],
                "구역": r["구역"],
                "입장": in_t,
                "퇴장": r["시각"],
                "체류": mins
            })

    missing = [{"사번": wid, "구역": zone, "입장": in_t} for (wid, zone), in_t in inside.items()]
    return stays, missing

    # --- ③ 파일 불러오기, 체류 시간 초과 판별 및 출력 ---
with open(ACCESS, "r", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

with open(CONFIG, "r", encoding="utf-8") as f:
    config = json.load(f)

stays, missing = calc_stays(rows)

over_count = 0
for s in stays:
    limit = config["zones"][s["구역"]]["max_stay_min"]
    mark = ""
    if s["체류"] > limit:
        over_count += 1
        mark = f"  ← 초과 (기준 {limit}분)"
    print(f"  {s['사번']} {s['구역']} {s['입장']}~{s['퇴장']} {s['체류']}분{mark}")
    
print("체류 초과:", over_count, "건")
print("퇴장 기록 없음:", missing)