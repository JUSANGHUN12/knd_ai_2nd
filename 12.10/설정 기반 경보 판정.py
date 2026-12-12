# ■ 문제  이벤트 40건을 구역 설정으로 판정해 저장하고, 신뢰도 기준을 낮춰 다시 판정해 비교하라.﻿
# ■ 데이터  data/config.json (구역별 risk, min_confidence), data/standard_events.csv
# ■ 판정 규칙 (위에서부터)
#    설정 없는 구역 → 설정없음 / 신뢰도 < 구역 기준 → 보류
#    구역 위험도 상 + 심각도 상 → 즉시경보 / 나머지 → 기록
# ■ 만들 함수  load_config, load_events(신뢰도 float), decide(event, config), run(events, config) → 판정별 건수
# ■ 저장  판정 칸을 더해 events/decisions.csv
# ■ 실험  A구역 기준 0.7, D구역 0.75로 낮춰 다시 run → 판정별 "전 → 후" 비교
# ■ 출력 예
#    즉시경보: 5건 → 7건 / 보류: 15건 → 7건
# ■ 보고  기준을 낮추면 무엇이 늘고 어떤 위험이 생기는지 주석 2줄로 적는다
#
# [힌트] 막히면 하나씩 보세요
#   • decide는 return을 위에서부터 차례로 - 조건 순서가 결과를 바꾼다
#   • run 안에서 e["판정"] = decide(e, config)로 칸을 추가
#   • 판정별 건수 딕셔너리를 0으로 미리 만들어 두면 편하다
#   • 실험 전 결과를 before 변수에 보관해 두고 비교
#   • 보류가 줄면 경보가 는다 → 오탐(잘못된 경보)도 늘 수 있다

import csv, json, os
CONFIG = "data/config.json"
EVENTS = "data/standard_events.csv"

# 여기에 코드를 작성하세요
import csv, json, os

CONFIG = "data/config.json"
EVENTS = "data/standard_events.csv"

# ① 설정(JSON) 불러오기
def load_config(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

# ② 이벤트(CSV) 불러오기 (신뢰도는 실수 float로 변환)
def load_events(path):
    with open(path, "r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["신뢰도"] = float(r["신뢰도"])
    return rows

# ③ 이벤트 1건을 구역 설정에 따라 판정하는 함수 (조건 순서 엄수)
def decide(event, config):
    info = config["zones"].get(event["위치"])
    if info is None:
        return "설정없음"
    if event["신뢰도"] < info["min_confidence"]:
        return "보류"
    if info["risk"] == "상" and event["심각도"] == "상":
        return "즉시경보"
    return "기록"

# ④ 전체 이벤트를 판정해 '판정' 칸을 추가하고 판정별 건수 딕셔너리를 반환하는 함수
def run(events, config):
    counts = {"즉시경보": 0, "보류": 0, "기록": 0, "설정없음": 0}
    for e in events:
        decision = decide(e, config)
        e["판정"] = decision
        counts[decision] += 1
    return counts

# --- 1차 실행 (기존 기준) 및 CSV 저장 ---
config = load_config(CONFIG)
events = load_events(EVENTS)
before = run(events, config)  # 실험 전 결과를 before에 보관

# ★ 1차 즉시경보 목록 및 건수 추출 (제시하신 코드 적용)
alerts_before = [e["발생시각"] + " " + e["위치"] + " " + e["유형"] for e in events if e["판정"] == "즉시경보"]
print("[실험 전] 즉시경보 :", len(alerts_before), "건")
for a in alerts_before:
    print("  -", a)

os.makedirs("events", exist_ok=True)
with open("events/decisions.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=events[0].keys())
    writer.writeheader()
    writer.writerows(events)

# --- 2차 실험 (A구역 기준 0.7, D구역 기준 0.75로 하향 조정) ---
config["zones"]["A구역"]["min_confidence"] = 0.7
config["zones"]["D구역"]["min_confidence"] = 0.75
after = run(events, config)

# ★ 2차 즉시경보 목록 및 건수 추출 (제시하신 코드 적용)
alerts_after = [e["발생시각"] + " " + e["위치"] + " " + e["유형"] for e in events if e["판정"] == "즉시경보"]
print("\n[실험 후] 즉시경보 :", len(alerts_after), "건")
for a in alerts_after:
    print("  -", a)

# --- 전 → 후 요약 비교 출력 ---
print(
    f"\n즉시경보: {before['즉시경보']}건 → {after['즉시경보']}건 / "
    f"보류: {before['보류']}건 → {after['보류']}건"
)