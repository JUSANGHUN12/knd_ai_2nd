# events = ["정상 09:00", "정상 09:15", "치명적 위험 09:30", "정상 09:45"]

# # (1) 이벤트 검사 + break
# for event in events:
#     print(f"검사: {event}")
#     if "치명적" in event:
#         print("🚨 즉시 중단 - 관제실 호출")
#         break

# # (2) 임계값을 넘는 첫 점수에서 멈추기
# scores = [30, 45, 82, 50, 95]
# for s in scores:
#     if s >= 80:
#         print(f"첫 위험 점수 {s} 발견")
#         break
#     print(f"{s}점 정상")

# logs = ["09:00 정상", "", "09:15 위험", "   ", "09:30 정상"]

# # (1) 빈 줄 건너뛰기
# for log in logs:
#     if not log.strip():
#         continue              # 빈 줄이면 아래를 건너뛰고 다음 줄로
#     print(f"처리: {log}")

# # (2) 주석 줄(#으로 시작) 건너뛰기
# config_lines = ["# 카메라 설정", "CAM01=ON", "# 끈 카메라", "CAM02=OFF"]
# for line in config_lines:
#     if line[0] == "#":
#         continue
#     print(f"설정: {line}")

# # (3) 무효 점수(0~100 밖) 건너뛰기
# scores = [78, -1, 92, 150, 45]
# for s in scores:
#     if not (0 <= s <= 100):
#         continue
#     print(f"유효 점수 {s}")

# cameras = ["CAM01", "CAM02", "CAM03"]
# workers = ["김안전", "이작업", "박관리", "정안전"]

# # (1) 카메라 × 작업자 매트릭스
# total = 0
# for cam in cameras:
#     print(f"[{cam}]")
#     for w in workers:
#         total += 1
#         print(f"  → {w}")
# print(f"총 {total}건 ({len(cameras)} × {len(workers)})")

# # (2) 시간대 × 카메라 점검표
# for hour in range(9, 12):
#     line = f"{hour:02d}시 |"
#     for cam in cameras:
#         line += f" {cam} ✓"
#     print(line)

# workers = ["김안전", "이작업", "박관리", "정안전"]
# helmets = [True, False, True, False]
# vests = [True, True, False, False]

# # (1)(2) 헬멧 미착용 수 세기 + 이름 출력
# no_helmet = 0
# for i in range(len(workers)):
#     if not helmets[i] :
#         no_helmet += 1
#         print(f"✗ {workers[i]} 헬멧 미착용")
# print(f"미착용 {no_helmet}명 / 전체 {len(workers)}명")

# # (3) 헬멧과 조끼 모두 착용한 사람 세기
# both = 0
# for i in range(len(workers)):
#     if helmets[i] and vests[i]:
#         both += 1
# print(f"완전 착용 {both}명")

# workers = ["김안전", "이작업", "박관리", "정안전", "최작업"]

# # (1) 번호 매기기
# for i, name in enumerate(workers, start=1):
#     print(f"{i}번 작업자: {name}")

# # (2) 진행 표시 [1/5]
# for i, name in enumerate(workers, start=1):
#     print(f"[{i}/{len(workers)}] {name} 점검 중...")

# # (3) 첫 번째와 마지막만 다르게
# for i, name in enumerate(workers, start=1):
#     if i == 1:
#         print(f"{name} - 첫 점검")
#     elif i == len(workers):
#         print(f"{name} - 마지막 점검")

# workers = ["김안전", "이작업", "박관리"]
# times = ["09:00", "09:15", "09:30"]
# ppe = [True, False, True]

# # (1) 두 명단 zip
# for name, time in zip(workers, times):
#     print(f"{time} {name} 입장")

# # (2) 세 명단 zip + 조건
# for name, time, p in zip(workers, times, ppe):
#     mark = "V" if p else "X"
#     print(f"{mark} {time} {name}")

# # (3) enumerate + zip : 괄호로 묶어서 받는다
# for i, (name, time) in enumerate(zip(workers, times), start=1):
#     print(f"{i}. {name} {time}")

# events = ["CAM01","CAM02","CAM01","CAM03","CAM01","CAM02"]
# c1 = 0
# c2 = 0
# c3 = 0
# total = 0
# for i in events:
#     if i == "CAM01":
#         c1 += 1
#     elif i == "CAM02":
#         c2 += 1
#     elif i == "CAM03":
#         c3 += 1
#     total += 1

# if c1 > c2 and c1 > c3:
#     max_cam = "CAM01"
# elif c2 > c1 and c2 > c3:
#     max_cam = "CAM02"
# else:
#     max_cam = "CAM03"
# print(f"CAM01:{c1}, CAM02:{c2}, CAM03:{c3}")
# print(f"최다 발생 카메라: {max_cam} {max(c1, c2, c3)}건")
# print(f"합계:{total}건 / 이벤트:{len(events)}")
# hour = 0
# score = 0
# midnight = 0
# morning = 0
# day = 0
# night = 0
# for hour in range(24):
#     score = 0
#     if hour <= 5:
#         score += 50
#         status = "심야"
#         midnight += 1
#     elif hour <= 8:
#         score += 60
#         status = "아침 점검"
#         morning += 1
#     elif hour <= 17:
#         score += 70
#         status = "정규 작업"
#         day += 1
#     elif hour <= 23:
#         score += 60
#         status = "야간"
#         night += 1
#     print(f"{hour:02d}:00 {status} (경보 기준 {score})점")
# print(f"심야 {midnight}h, 아침 {morning}h, 정규 {day}h, 야간 {night}h")

# times = ["09:00","10:00","11:00","12:00","13:00"]
# scores = [25, 35, 78, 45, 82]
# total = 0
# max_score = scores[0]
# max_time= times[0]
# for time, s in zip(times,scores):
#     total += s
#     if max_score < s:
#         max_score = s
#         max_time = time
#     if s > 70:
#         print(f"{time} {s}점")
# print(f"합계 {total}, 평균 {total/len(scores):.1f}")
# print(f"최고 {max_score}점 ({max_time})")

detections = "OOOXOOXXXOOOOXXOOOOO"
streak = 0
violate = 0
for num, x in enumerate(detections, start =1):
    if x == "X":
        print(f"프레임 {num:02d}: 안전모 미착용")
        violate += 1
rate = violate/len(detections)
print(f"전체 {len(detections)}프레임 중 위반 {violate}회 ({rate*100:.0f}%)")

for num, x in enumerate(detections, start =1):
     if x == "X":
        streak += 1
        if streak == 3:
            print(f"프레임 {num:02d}: 3프레임 연속 미착용 - 알림")
     else:
        streak = 0
     
