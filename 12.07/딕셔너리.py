# worker = {"id": "W2026045", "name": "김안전", "team": "안전팀", "score": 78}

# # (2) 키로 꺼내기
# print(f"ID: {"id"}, 이름: {worker['name']}")
# print(f"팀: {worker['team']}, 점수: {"score"}점")

# # (3) 값으로 리스트도 넣을 수 있다
# worker["ppe"] = ["helmet", "vest"]
# print(f"보호구 {len(worker["ppe"])}개: {worker['ppe']}")

# # (4) 튜플을 키로 : 좌표 → 위험도
# risk_map = {(50, 100): "중간", (200, 300): "높음"}
# print(risk_map[(50, 100)])

# worker = {"id": "W2026045", "name": "김안전", "score": 78, "temp_pass": "T-0412"}

# # (1) 추가와 수정 : 같은 문법, 키가 있느냐 없느냐의 차이
# worker["team"] = "안전팀"        # 추가
# worker["score"] = 80              # 수정
# print(worker)

# # (2) 여러 항목을 한 번에
# worker.update({"grade": "A", "zone": "B구역"})
# print(worker)

# # (3) 만료된 임시출입증 삭제 : 값도 돌려받기
# expired = worker.pop("temp_pass")
# print(f"만료 처리: {expired}")

# # (4) 없을 수도 있는 키 안전 삭제
# token = worker.pop("token", None)
# print(f"token: {token}")
# print(worker)

# worker = {"name": "김안전", "score": 78}

# # (1) 없는 키는 기본값으로
# print(f"연락처: {worker.get('phone', "미등록")}")
# print(f"점수: {worker.get('score', 0)}")

# # (2) 카메라별 이벤트 수 : 카운터 패턴
# events = ["CAM01", "CAM03", "CAM01", "CAM02", "CAM01"]
# counts = {}
# for cam in events:
#     counts[cam] = counts.get(cam, 0) + 1
# print(counts)

# # (3) 작업자별 점수 합계와 횟수 → 평균
# records = [("김안전", 78), ("이작업", 92), ("김안전", 84)]
# total, cnt = {}, {}
# for name, s in records:
#     total[name] = total.get(name, 0) + s
#     cnt[name] = cnt.get(name, 0) + 1
# print(f"김안전 평균 {total['김안전'] / cnt['김안전']:.1f}")

from multiprocessing import Value


# events = [("CAM01", "김안전", 30),
#           ("CAM03", "이작업", 65),
#           ("CAM01", "박관리", 78),
#           ("CAM02", "김안전", 82)]

# # (1) 카메라별 이벤트 수
# cam_counts = {}
# for cam, name, score in events:
#     cam_counts[cam] = cam_counts.get(cam, 0) + 1

# # (2) items()로 출력
# for cam, cnt in cam_counts.items() :
#     print(f"{cam}: {cnt}건")

# # (3) keys / values
# print("카메라 목록:", list(cam_counts.keys()))
# print(f"총: {sum(cam_counts.values())}건")

# workers = {
#     "W001": {"name": "김안전", "score": 78},
#     "W002": {"name": "이작업", "score": 92},
#     "W003": {"name": "박관리", "score": 85},
# }

# # (1) 바깥은 items()로, 안쪽은 키로
# for wid, info in workers.items():
#     print(f"{wid} {info['name']}: {info['score']}점")

# # (2) 80점 이상만
# for wid, info in workers.items():
#     if info['score'] >= 80:
#         print(f"  우수: {info['name']}")

# # (3) 평균 : 점수만 모은 리스트
# scores = [info["score"] for info in workers.values()]
# print(f"평균 {sum(scores) / len(scores):.1f}점")

# workers = {
#     "W001": {"name": "김안전", "zone": "A구역", "time": "09:00",
#              "ppe": {"helmet": True, "vest": True}},
#     "W002": {"name": "이작업", "zone": "B구역", "time": "09:10",
#              "ppe": {"helmet": True, "vest": False}},
#     "W003": {"name": "박관리", "zone": "B구역", "time": "09:20",
#              "ppe": {"helmet": False, "vest": False}},
# }

# # (1) 3단계 접근
# print(workers["W002"]["ppe"]["vest"])        # False

# # (2) 미착용자 이름과 위치
# for wid, info in workers.items():
#     if not (info["ppe"]["helmet"] and info["ppe"]["vest"]):
#         print(f"✗ {info['name']} ({info['zone']} {info['time']})")

# # (3) 현장 조치 후 갱신 : 이작업이 조끼를 착용
# workers["W002"]["ppe"]["vest"] = True

# # (4) 완전 착용 인원
# complete = 0
# for info in workers.values():
#     if info["ppe"]["helmet"] and info["ppe"]["vest"]:
#         complete += 1
# print(f"완전 착용 {complete}/{len(workers)}명")

# names = ["김안전", "이작업", "박관리", "정안전"]
# scores = [78, 85, 65, 92]

# # (1) 두 리스트 → 딕셔너리
# name_score = {n: s for n, s in zip(names, scores)}
# print(name_score)

# # (2) 변환 : 모두 +5
# bonus = {n: s + 5 for n, s in name_score.items()}
# print(bonus)

# # (3) 고르기 : 80점 이상
# high = {n: s for n, s in name_score.items() if s >= 80}
# print(high)

# # (4) 뒤집기 : 점수 → 이름
# by_score = {s: n for n, s in name_score.items()}
# print(by_score[92])

# log = ["CAM01", "CAM03", "CAM01", "CAM02", "CAM03"]
# cams = set(log)
# print(f"카메라 {len(cams)}대: {sorted(cams)}")

# # (2) 오전·오후 작업자
# morning = {"김안전", "이작업", "박관리"}
# afternoon = {"박관리", "정안전", "최작업"}
# print("오늘 전원:", sorted(morning | afternoon))
# print("종일 근무:", morning & afternoon)
# print("오전만:", sorted(morning - afternoon))

# # (3) 빠진 보호구
# required = {"helmet", "vest", "shoes"}
# worn = {"helmet"}
# print("미착용:", sorted(required - worn))


# events = [
#     ("09:00", "CAM01", "정상"),
#     ("09:15", "CAM02", "위험"),
#     ("09:30", "CAM01", "위험"),
# ]

# workers = {
#     "W001": "김안전",
#     "W002": "이작업",
# }

# cam_coords = {
#     "CAM01": (120, 80),
#     "CAM02": (300, 150),
# }

# active_cams = {"CAM01", "CAM02"}

# danger_counts = {}
# for time, cam, status in events:
#     if status == "위험":
#         danger_counts[cam] = danger_counts.get(cam, 0) + 1

# morning = {"김안전", "이작업"}
# afternoon = {"이작업", "박관리"}
# all_day = morning & afternoon

# # 출력 예시 형식에 맞춰 출력
# x, y = cam_coords["CAM02"]
# print(f"이벤트 {len(events)}건")
# print(f"마지막 {events[-1][0]}")
# print(f"W002 = {workers['W002']}") 
# print(f"CAM02 위치 x={x}, y={y}")
# print(f"CAM03 켜짐? {'CAM03' in active_cams}")
# print(f"카메라별 위험: {danger_counts}")
# print(f"종일 근무: {all_day}")

# REQUIRED = {"helmet", "vest", "shoes"}
# workers = {
#     "W001": {"name": "김안전", "team": "A팀", "ppe": {"helmet", "vest", "shoes"}},
#     "W002": {"name": "이작업", "team": "B팀", "ppe": {"helmet"}},
#     "W003": {"name": "박관리", "team": "A팀", "ppe": {"helmet", "vest"}},
#     "W004": {"name": "정안전", "team": "B팀", "ppe": set()},
# }

# team_missing = {}       
# item_missing = {}       
# danger_workers = []     


# for wid, info in workers.items():
#     name = info["name"]
#     team = info["team"]
#     missing = REQUIRED - info["ppe"]        
#     if missing:                             
    
#         print(f"× {name}: {(missing)} 미착용")
#         team_missing[team] = team_missing.get(team, 0) + 1
#         for item in missing:
#             item_missing[item] = item_missing.get(item, 0) + 1

#         if len(missing) >= 2:
#             danger_workers.append(name)
#     else:
#         print(f"✓ {name}: 완전 착용")

# print(f"팀별 미착용: {team_missing}")
# print(f"종류별 부족: {item_missing}")
# print(f"위험 작업자: {danger_workers}")

# events = [("09:05", "CAM01", "정상", 25), ("09:15", "CAM03", "위험", 78),
#           ("09:40", "CAM01", "PPE미착용", 60), ("10:20", "CAM01", "위험", 82),
#           ("10:45", "CAM02", "정상", 30), ("11:10", "CAM03", "위험", 91)]

# cam_counts = {}
# t_counts = {}
# matrix = {}
# top_scores = {}

# for t, cam, kind, score in events:
#     cam_counts[cam] = cam_counts.get(cam, 0) + 1
#     hour = t[0:2] + "시"
#     t_counts[hour] = t_counts.get(hour, 0) + 1

#     if cam not in matrix:
#         matrix[cam] = {}
#     matrix[cam][kind] = matrix[cam].get(kind, 0) + 1

#     if score > top_scores.get(cam, 0):
#         top_scores[cam] = score

# print(f"카메라별: {cam_counts}")
# print(f"시간대별: {t_counts}")

# for cam, kinds in matrix.items():
#     print(f" {cam}: {kinds}")

# print(f"카메라별 최고 점수: {top_scores}")

access_log = [("08:50", "김안전", "입장", "정문"), ("09:10", "김안전", "이동", "고압설비실"),
              ("09:00", "이작업", "입장", "정문"), ("09:30", "이작업", "이동", "A구역"),
              ("09:40", "박관리", "입장", "정문"), ("10:00", "박관리", "이동", "고압설비실"),
              ("10:20", "박관리", "퇴장", "정문")]
danger_zones = {"고압설비실"}
inside = set()
paths = {}
visitors = {}

for time, name, act, zone in access_log:
    if act == "입장":
        inside.add(name)
    elif act == "퇴장" or name not in inside:
        if name in inside:
            inside.remove(name)
    if name not in paths:
        paths[name] = []
    paths[name].append((time, zone))

    if zone not in visitors:
        visitors[zone] = set()
    visitors[zone].add(name)

danger_visitors = set()
for dz in danger_zones:
    danger_visitors |= visitors.get(dz, set())

check_now = inside & danger_visitors

print(f"현재 안: {sorted(inside)}")
for name, route in paths.items():
    route_str = ">".join([z for t, z in route])
    print(f" {name}: {route_str}")
print(f"위험구역 방문자: {sorted(danger_visitors)}")
print(f"지금 확인할 사람: {sorted(check_now)}")

