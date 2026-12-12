# # 정답 출력 : 처리 26, 깨진줄 3, WARN 15, 유형별 {"헬멧미착용": 5, ...}, 평균신뢰도 0.85
# import json

# def parse_line(line):
#     parts = line.strip().split()
#     return {"발생시각": parts[0] + " " + parts[1], "수준": parts[2], "위치": parts[3],
#             "유형": parts[4], "신뢰도": float(parts[5])}

# def parse_file(path):
#     events, bad = [], 0
#     with open(path, "r", encoding="utf-8") as f:
#         for line in f:
#             if not line.strip() or line.strip().startswith("#"):
#                 continue
#             try:
#                 events.append(parse_line(line))
#             except (IndexError, ValueError):
#                 bad += 1
#     return events, bad

# def count_by(events, key):
#     counts = {}
#     for e in events:
#         counts[e[key]] = counts.get(e[key], 0) + 1
#     return counts

# def summarize(events, bad):
#     warns = [e for e in events if e["수준"] == "WARN"]
#     avg = sum([e["신뢰도"] for e in warns]) / len(warns)
#     return {"처리": len(events), "깨진줄": bad, "WARN": len(warns),
#             "구역별": count_by(warns, "위치"),
#             "유형별": count_by(warns, "유형"),
#             "평균신뢰도": round(avg, 2)}

# events, bad = parse_file("data/control_log.txt")
# print(json.dumps(summarize(events, bad), ensure_ascii=False))

# 요청했던 것 : 위반 목록에서 시(hour)별 건수 {8: 2, 9: 1, ...}를 시 오름차순으로,
#              가장 많은 시와 건수를 (시, 건수)로, 위반이 없으면 (None, 0)
# def count_by_hour(violations):
#     counts = {}
#     for v in violations:
#         hour = int(v["시각"][:2])
#         counts[hour] = counts.get(hour, 0) + 1
#     return dict(sorted(counts.items()))

# def peak_hour(violations):
#     counts = count_by_hour(violations)
#     if not counts:
#         return None, 0
#     hour = max(counts, key=counts.get)
#     return hour, counts[hour]

# sample = [{"시각": "08:10"}, {"시각": "08:55"}, {"시각": "09:25"}, {"시각": "10:30"}, {"시각": "10:31"}, {"시각": "10:59"}]
# print(count_by_hour(sample), peak_hour(sample))

# # 여기에 assert 테스트를 4개 이상 쓰세요 (정상 · 경계 · 엣지)

# assert count_by_hour(sample) == {8: 2, 9: 1, 10: 3}, "시간대별 건수 오류"
# assert peak_hour(sample) == (10, 3), "피크 시간 오류"

# boundary = [{"시각": "10:00"}, {"시각": "09:59"}]
# assert list(count_by_hour(boundary).keys()) == [9, 10], "9시-10시 숫자 정렬 오류"

# assert count_by_hour([]) == {}, "빈 리스트 집계 오류"
# assert peak_hour([]) == (None, 0), "빈 리스트 피크 오류"

# 기능 후보 [A] 작업자별 총 체류 시간 [B] 시간대별 위반 건수 [C] 위반 2건 이상 작업자 CSV 내보내기
# 1) prompt_log.md에 5요소 프롬프트  2) 의사코드 검토  3) 코드 받기  4) 줄마다 내 말로 주석
# 5) 검증 5단계 체크와 테스트  6) 리포트·보고에 반영  7) commit·push
# 아래 [10일차 추가] 자리에 새 함수를 넣으세요
import csv, json, os
from datetime import datetime

def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def load_access(path):
    with open(path, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def to_time(hhmm):
    return datetime.strptime("2026-12-03 " + hhmm, "%Y-%m-%d %H:%M")

def check_entry(row, workers):
    """입장 한 건의 위반 유형 리스트"""
    info = workers.get(row["사번"])
    if info is None:
        return ["미등록"]
    found = []
    if row["구역"] not in info["허가구역"]:
        found.append("미허가구역")
    if not info["안전교육"]:
        found.append("교육미이수")
    if row["헬멧"] != "Y" or row["조끼"] != "Y":
        found.append("PPE미착용")
    return found

def check_stays(rows, config):
    """체류초과·퇴장누락 위반 리스트 (시각, 사번, 구역, 유형)"""
    inside, found = {}, []
    for r in rows:
        key = (r["사번"], r["구역"])
        if r["방향"] == "IN":
            inside[key] = r["시각"]
        elif key in inside:
            t_in = inside.pop(key)
            minutes = (to_time(r["시각"]) - to_time(t_in)).total_seconds() / 60
            if minutes > config["zones"][r["구역"]]["max_stay_min"]:
                found.append((t_in, r["사번"], r["구역"], "체류초과"))
    for key, t_in in inside.items():
        found.append((t_in, key[0], key[1], "퇴장누락"))
    return found

def analyze(rows, workers, config):
    found = []
    for r in rows:
        if r["방향"] == "IN":
            for kind in check_entry(r, workers):
                found.append((r["시각"], r["사번"], r["구역"], kind))
    found = found + check_stays(rows, config)
    result = []
    for t, wid, zone, kind in sorted(found):
        name = workers.get(wid, {}).get("이름", "미등록자")
        result.append({"시각": t, "사번": wid, "이름": name, "구역": zone, "유형": kind})
    return result

def count_by(items, key):
    counts = {}
    for it in items:
        counts[it[key]] = counts.get(it[key], 0) + 1
    return counts

def make_report(rows, violations):
    by_kind = count_by(violations, "유형")
    by_name = count_by(violations, "이름")
    top_kind = sorted(by_kind.items(), key=lambda kv: kv[1], reverse=True)[0]
    top_zone = sorted(count_by([v for v in violations if v["유형"] == top_kind[0]], "구역").items(),
                      key=lambda kv: kv[1], reverse=True)[0][0]
    repeat = [n for n, c in by_name.items() if c >= 3]
    entries = len([r for r in rows if r["방향"] == "IN"])
    lines = [f"오늘 입장 {entries}건에서 위반 {len(violations)}건이 확인되었습니다.",
             f"가장 많은 위반은 {top_kind[0]}({top_kind[1]}건)이며 {top_zone}에서 가장 많았습니다.",
             f"위반 3건 이상 작업자({', '.join(repeat)})는 면담과 교육이 필요합니다."]
    return {"date": "2026-12-03", "입장": entries, "위반": len(violations),
            "유형별": by_kind, "작업자별": by_name, "구역별": count_by(violations, "구역"),
            "보고": lines, "상세": violations}

# ===== [10일차 추가] =====

def stay_minutes_by_worker(rows):
    # 같은 사번·같은 구역의 입장과 퇴장만 더한다. 퇴장이 없으면 체류 시간에 넣지 않는다.
    inside = {}
    totals = {}
    for r in rows:
        key = (r["사번"], r["구역"])
        if r["방향"] == "IN":
            inside[key] = r["시각"]
        elif key in inside:
            t_in = inside.pop(key)
            minutes = (to_time(r["시각"]) - to_time(t_in)).total_seconds() / 60
            totals[r["사번"]] = totals.get(r["사번"], 0) + minutes
    return totals

def count_by_hour(violations):
    # "08:10"의 앞 두 글자를 시로 본다
    counts = {}
    for v in violations:
        hour = int(v["시각"][:2])
        counts[hour] = counts.get(hour, 0) + 1
    return dict(sorted(counts.items()))

def peak_hour(violations):
    counts = count_by_hour(violations)
    if not counts:
        return None, 0
    hour = max(counts, key=counts.get)
    return hour, counts[hour]

# ===== [10일차 추가 끝] =====

workers = load_json("data/workers.json")
config = load_json("data/config.json")
rows = load_access("data/access_log.csv")
violations = analyze(rows, workers, config)
report = make_report(rows, violations)

folder = os.path.join("safety_note", "day09")
os.makedirs(folder, exist_ok=True)
with open(os.path.join(folder, "access_report_20261203.json"), "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=2)

print("유형별:", report["유형별"])
print("작업자별:", report["작업자별"])
print("구역별:", report["구역별"])
for v in violations[:5]:
    print(" ", v["시각"], v["이름"], v["구역"], v["유형"])
print("  ... 총", len(violations), "건")
print("[관리자 보고]")
for line in report["보고"]:
    print(" ", line)

print("[작업자별 총 체류 시간]")
for wid, minutes in stay_minutes_by_worker(rows).items():
    name = workers.get(wid, {}).get("이름", "미등록자")
    print(f"  {name}({wid}): {minutes:.0f}분")

by_hour = count_by_hour(violations)
hour, count = peak_hour(violations)
print("시간대별:", by_hour)
print(f"위반이 가장 많은 시간대는 {hour}시({count}건)로, 이 시간 순찰을 늘려야 합니다.")
