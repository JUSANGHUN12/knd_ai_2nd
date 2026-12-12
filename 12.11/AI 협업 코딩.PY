# import csv
# from pathlib import Path

# def load_access(path):
#     # csv를 딕셔너리 목록으로 읽는다
#     with open(path, "r", encoding="utf-8") as f:
#         return list(csv.DictReader(f))

# def count_entries_by_zone(rows):
#     # 구역 이름 -> 입장 횟수
#     counts = {}
#     for row in rows:
#         # 퇴장(OUT)은 입장 건수에서 뺀다
#         if row["방향"] != "IN":
#             continue
#         zone = row["구역"]
#         # 처음 보는 구역은 0에서 시작해서 1을 더한다
#         counts[zone] = counts.get(zone, 0) + 1

#     # 입장 기록이 없으면 최빈 구역도 없다
#     if not counts:
#         return counts, None

#     # 입장 수가 가장 큰 구역. 동점이면 먼저 나온 구역
#     top = max(counts, key=counts.get)
#     return counts, top

# # 이 파일 위치와 상관없이 프로젝트의 data 폴더를 찾는다
# data_path = Path(__file__).resolve().parents[1] / "data" / "access_log.csv"
# rows = load_access(data_path)
# counts, top = count_entries_by_zone(rows)
# print("구역별 입장:", counts)
# print("가장 붐빈 구역:", top)

# 1) 02_pseudocode.md로 의사코드를 받아 검토하고, 코드를 요청한다
# 2) 받은 filter_events를 붙여 넣고 줄마다 주석
# 3) 아래 4줄이 WARN 15 / A구역 6 / 신뢰도 0.9 이상 6건 / ERROR 2 가 나오는지 확인
# def parse_line(line):
#     parts = line.strip().split()
#     return {"발생시각": parts[0] + " " + parts[1], "수준": parts[2], "위치": parts[3],
#             "유형": parts[4], "신뢰도": float(parts[5])}

# # 여기에 filter_events를 붙여 넣으세요
# def filter_events(events, level="WARN", zone=None, min_conf=0.8):
#     result = []
#     for event in events:
#         if event["수준"] != level:
#             continue
#         if zone is not None and event["위치"] != zone:
#             continue
#         if event["신뢰도"] < min_conf:
#             continue
#         result.append(event)
#     return result

# events = []
# with open("data/control_log.txt", "r", encoding="utf-8") as f:
#     for line in f:
#         try:
#             events.append(parse_line(line))
#         except (IndexError, ValueError):
#             continue
# print("WARN 전체:", len(filter_events(events, min_conf=0)))
# print("A구역 WARN:", len(filter_events(events, zone="A구역")))
# print("신뢰도 0.9 이상:", [e["발생시각"][11:16] for e in filter_events(events, min_conf=0.9)])
# print("ERROR:", len(filter_events(events, level="ERROR", min_conf=0)))

# 요구사항 : 신뢰도 0.7 이상만 알림, fire·smoke = critical / 나머지 warning,
#           표준 라이브러리만, timestamp는 ISO 형식, 필수 키가 없으면 None
# 5단계 : 시그니처 → 의존성 → 핵심 로직(경계값 0.7, 0.699) → 적합성(도메인) → 예외(엣지)
# 찾은 문제를 아래 주석에 적고, 수정 요청 4원칙으로 AI에게 요청한 뒤 고친다
# from datetime import datetime

# def make_alert(d: dict):
#     if "confidence" not in d or "label" not in d:
#         return None
#     if d["confidence"] < 0.7:
#         return None
#     levels = {"fire": "critical", "smoke" : "critical"}

#     return {"message": f"{d['label']} 감지 ({d['confidence'] * 100:.0f}%)",
#             "level": levels.get(d["label"], "warning"),
#             "timestamp": datetime.now().isoformat(timespec="seconds")}

# tests = [{"label": "fire", "confidence": 0.7}, {"label": "fire", "confidence": 0.699},
#          {"label": "smoke", "confidence": 0.9}, {"label": "person", "confidence": 0.95},
#          {"confidence": 0.9}]
         
# results = [make_alert(t) for t in tests]
# shown = [r["level"] if r else None for r in results]
# print(f"문제 {len(tests)}개 / 0.7 > {shown[0]}, 0.699 > {shown[1]}, smoke > {shown[2]}, 키 없음 > {shown[4]}")

# 1) Cursor에서 safety_note 저장소 폴더 열기 → 왼쪽 파일 목록에 day01~day09가 보인다
# 2) Tab 자동완성 켜기 : 설정 → 컨트롤 쉬프트 p 켜기 (10일차부터 허용)
# 3) .cursor/rules/course.md 만들고 24번 규칙 붙여 넣기
# 4) Chat(Ctrl+L)에 @access_analyzer.py 첨부 →
#    "check_stays 함수가 하는 일을 초보자에게 설명해 줘. 코드는 바꾸지 마"
#    → 확인한 것 : 
   
# check_stays는 출입 기록을 위에서부터 읽으며, 두 가지 위반만 찾습니다.

# 체류초과: 들어왔다가 나갔는데, 그 구역의 허용 시간보다 오래 머문 경우
# 퇴장누락: 들어왔는데 끝까지 나간 기록이 없는 경우
# 같은 사람의 같은 구역을 한 쌍으로 봅니다. 키는 (사번, 구역)입니다.

# IN이면 “이 사람이 이 구역에 들어온 시각”을 적어 둡니다.
# 나중에 같은 사번·같은 구역의 OUT이 나오면, 들어온 시각을 지우고 머문 시간을 계산합니다. 분 단위이며, 구역 설정의 max_stay_min보다 크면 체류초과입니다.
# 기록을 다 본 뒤에도 들어오기만 하고 나가지 않은 사람이 남아 있으면 퇴장누락입니다.
# 예를 들어 A구역 허용 시간이 30분일 때, 08:00에 들어와서 08:40에 나가면 40분이므로 체류초과입니다. 08:00에 들어왔는데 OUT이 없으면 퇴장누락입니다. 들어온 기록 없이 OUT만 있으면 짝이 없으므로 넘어갑니다.

# 반환값은 (들어온 시각, 사번, 구역, 유형)이 모인 리스트입니다.

# 5) Inline Edit(Ctrl+K) : make_report의 보고 첫 문장만 선택 →
#    "끝에 '(입장 대비 위반 비율 ○%)'를 붙여 줘"
#    → 바뀐 줄 수 : lines = [f"오늘 입장 {entries}건에서 위반 {len(violations)}건이 확인되었습니다. (입장 대비 위반 비율 {len(violations) / entries * 100:.0f}%)", / 의도와 다른 변경 : 입장 대비 위반 비율을 계산하는 부분을 추가하였습니다.
# 6) 변경 검토 : 초록(추가)·빨강(삭제) 줄 확인 → 마음에 안 들면 undo 로 되돌리기
# 7) Rules 전후 비교 : 같은 질문을 Rules 없이 / 있이 → 달라진 점 : 영어 및 주석 표시 x