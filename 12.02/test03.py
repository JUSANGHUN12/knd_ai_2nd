# # # # # # # # # # # # 로그 한 줄 문자열을 split으로 분해하기

# # # # # # # # # # # # STEP 1. 로그 한 줄을 쉼표로 자르기

# # # # # # # # # # # log = "2026-04-30 09:15:23,CAM01,위험감지,78,김안전"

# # # # # # # # # # # # STEP 4에서는 위 줄만 아래로 바꿔서 다시 실행 (코드는 그대로)

# # # # # # # # # # # # log = "2026-04-30 10:02:11,CAM02,PPE미착용,65,이작업"

# # # # # # # # # # # parts = log.split(',')              # 쉼표 기준으로 자르기

# # # # # # # # # # # print("=" * 30)

# # # # # # # # # # # print("STEP 1. split 결과")

# # # # # # # # # # # print(parts)

# # # # # # # # # # # print(f"조각 수: {len(parts)}")     # 조각 개수 → 5

# # # # # # # # # # # # STEP 2. 조각을 이름 있는 변수에 담기

# # # # # # # # # # # timestamp = parts[0]             # 2026-04-30 09:15:23

# # # # # # # # # # # camera = parts[1]                # CAM01

# # # # # # # # # # # event_type = parts[2]            # 위험감지

# # # # # # # # # # # score = int(parts[3])              # 78 (계산에 쓸 거니까 숫자로)

# # # # # # # # # # # worker_name = parts[4]           # 김안전

# # # # # # # # # # # print("=" * 30)

# # # # # # # # # # # print("STEP 2. 필드 분리")

# # # # # # # # # # # print(f"시각: {timestamp}")

# # # # # # # # # # # print(f"카메라: {camera}")

# # # # # # # # # # # print(f"이벤트: {event_type}")

# # # # # # # # # # # print(f"점수: {score} (자료형: {type(score)})")

# # # # # # # # # # # print(f"작업자: {worker_name}")

# # # # # # # # # # # print(f"점수 + 10 = {score + 10}")

# # # # # # # # # # # # STEP 3. 두 번 자르기 - 날짜·시간 → 연월일·시분초

# # # # # # # # # # # dt = timestamp.split(' ')          # 띄어쓰기 기준 → ['2026-04-30', '09:15:23']

# # # # # # # # # # # date = dt[0]

# # # # # # # # # # # time = dt[1]

# # # # # # # # # # # ymd = date.split('-')              # 하이픈 기준 → ['2026', '04', '30']

# # # # # # # # # # # hms = time.split(':')              # 콜론 기준 → ['09', '15', '23']

# # # # # # # # # # # print("=" * 30)

# # # # # # # # # # # print("STEP 3. 날짜·시간 분해")

# # # # # # # # # # # print(f"날짜: {date} / 시간: {time}")

# # # # # # # # # # # print(f"연: {ymd[0]}, 월: {ymd[1]}, 일: {ymd[2]}")

# # # # # # # # # # # print(f"시: {hms[0]}, 분: {hms[1]}, 초: {hms[2]}")

# # # # # # # # # # # # 슬라이싱 방식과 비교 (결과가 같아야 함)

# # # # # # # # # # # print(f"슬라이싱으로 연도: {timestamp[0:4]} / split으로 연도: {ymd[0]}")

# # # # # # # # # # # # 정리 문장 (f-string으로 다시 합치기)

# # # # # # # # # # # print("=" * 30)

# # # # # # # # # # # print(f"[{ymd[1]}월 {ymd[2]}일 {hms[0]}:{hms[1]}] "

# # # # # # # # # # #       f"{camera}에서 {worker_name} 작업자 {event_type} (점수 {score})")   # 카메라, 작업자, 이벤트

# # # # # # # # # # # print("=" * 30)

# # # # # # # # # # # # STEP 4. 맨 위 log를 두 번째 로그로 바꾸고 다시 실행해 보세요.

# # # # # # # # # # # #         코드를 한 글자도 안 고쳐도 결과가 바뀌는지 확인!

# # # # # # # # # # # 문자열 검색 - in / find / count

# # # # # # # # # # log = "[09:15:23] CAM01 위험감지 점수78 / CAM02 정상 / CAM01 위험감지"

# # # # # # # # # # # 1. in - 있는지 없는지 (True / False)

# # # # # # # # # # print("위험" in log)            # True

# # # # # # # # # # print("화재" in log)            # False

# # # # # # # # # # print("화재" not in log)       # True  ← '없는지' 확인

# # # # # # # # # # # 2. find - 어디에 있는지 (위치 번호)

# # # # # # # # # # print(log.find("CAM01"))          # 11

# # # # # # # # # # print(log.find("화재"))            # 결과를 예상해 보세요: -1____

# # # # # # # # # # # find 결과로 슬라이싱

# # # # # # # # # # pos = log.find("CAM02")

# # # # # # # # # # print(log[pos:])                 # CAM02 정상 / CAM01 위험감지

# # # # # # # # # # print(log[pos:pos + 5])        # CAM02  (5글자)

# # # # # # # # # # # 3. count - 몇 번 나오는지

# # # # # # # # # # print(log.count("CAM01"))          # 2

# # # # # # # # # # print(log.count("정상"))           # 결과를 예상해 보세요: _1___

# # # # # # # # # # print(log.count("화재"))           # 결과를 예상해 보세요: __0__

# # # # # # # # # # print(log.count("위험"))           # 결과를 예상해 보세요: __2__  (왜 그럴까?)

# # # # # # # # # # # 4. 대소문자 구분

# # # # # # # # # # status = "WARN: helmet off"

# # # # # # # # # # print("warn" in status)                 # 결과를 예상해 보세요: __false_

# # # # # # # # # # print("warn" in status.lower())          # True  ← 소문자로 맞춘 뒤 검색

# # # # # # # # # # ppe_check.py
# # # # # # # # # has_helmet = True
# # # # # # # # # has_vest = False
# # # # # # # # # if has_helmet:
# # # # # # # # #     print("✓ 헬멧 착용")
# # # # # # # # # if has_vest:
# # # # # # # # #     print("✓ 조끼 착용")
# # # # # # # # # score = int(input("점수: "))
# # # # # # # # # if score >= 70:
# # # # # # # # #     print(f"⚠ 위험 {score}")

# # # # # # # # # error_fix.py - 에러 3개를 하나씩 고친다
# # # # # # # # score = 85
# # # # # # # # if score >= 70:
# # # # # # # #     print("위험 점수") # → SyntaxError: expected ':'
# # # # # # # # if score >= 50:
# # # # # # # #     print("주의 점수") # → IndentationError: expected an indented block
# # # # # # # # if score == 85:
# # # # # # # #     print("85점") # → SyntaxError: ... Maybe you meant '=='

# # # # # # # # 목표: if-else로 점수를 두 그룹(안전/위험)으로 분류한다

# # # # # # # # (1) 단순 분류

# # # # # # # score = int(input("위험 점수: "))

# # # # # # # if score >= 70:

# # # # # # #     status = "위험"

# # # # # # # else:
# # # # # # #      status = "안전"

# # # # # # # # (2) 메시지도 변수에 담기

# # # # # # # if score >= 70:

# # # # # # #  action = "즉시 조치 필요"

# # # # # # # else:

# # # # # # #  action = "안전"

# # # # # # # print(f"[{status}] 점수 {score} - {action}")

# # # # # # # # (3) PPE 착용 분기

# # # # # # # has_helmet = input("헬멧 착용? (y/n): ") == "y"

# # # # # # # if has_helmet:

# # # # # # #  print("헬멧 착용 - 진입 허용")

# # # # # # # else:

# # # # # # #  print("헬멧 미착용 - 진입 차단")

# # # # # # # 목표: if-elif-else로 점수를 등급으로 분류하고 등급별 조치를 정한다

# # # # # # score = int(input("위험 점수: "))

# # # # # # # (1) 등급 분류 : 큰 기준부터 차례로
# # # # # # if score >= 90:
# # # # # #     grade = "매우위험"
# # # # # # elif score >= 70:
# # # # # #     grade = "위험"
# # # # # # elif score >= 50:
# # # # # #     grade = "주의"
# # # # # # else:
# # # # # #     grade = "정상"

# # # # # # # (2) 등급별 조치
# # # # # # if grade == "매우위험":
# # # # # #     action = "작업 중지, 현장 대피"
# # # # # # elif grade == "위험":
# # # # # #     action = "관리자 즉시 확인"
# # # # # # elif grade == "주의":
# # # # # #     action = "감시 강화"
# # # # # # else:
# # # # # #     action = "정상 운영"

# # # # # # print(f"{score}점 → {grade} / {action}")
# # # # # # # 경계값 69, 70, 71, 49, 50, 89, 90 을 넣어 보고 결과를 적어 보자

# # # # # # 목표: 연쇄 비교와 조건 변수로 작업 시간이 적절한지 검증한다

# # # # # hour = int(input("시각 (0-23): "))

# # # # # # (1) 시간대 분류 : 조건을 이름 있는 변수에 담기
# # # # # in_main = 9 <= hour < 18
# # # # # in_overtime = 18 <= hour < 22

# # # # # if in_main:
# # # # #     print("정규 작업")
# # # # # elif in_overtime:
# # # # #     print("연장 근무")
# # # # # else:
# # # # #     print("야간/심야")

# # # # # # (2) 점수와 함께 검증 : 야간에는 기준을 더 엄격하게
# # # # # score = int(input("위험 점수: "))
# # # # # if not in_main and score >= 50:
# # # # #     print("근무 시간 외 + 주의 이상 → 작업 보류")
# # # # # else:
# # # # #     print("작업 가능")

# # # # # 목표: 3가지 PPE 착용 여부를 and / or / not 으로 검사한다

# # # # # y를 입력하면 True, 그 외는 False
# # # # h = input("헬멧? (y/n): ").lower() == "y"
# # # # v = input("조끼? (y/n): ").lower() == "y"
# # # # m = input("마스크? (y/n): ").lower() == "y"

# # # # # (1) 모두 착용
# # # # if h and v and m:
# # # #     print("✓ 모든 PPE 착용 - 진입 허용")
# # # # # (2) 하나라도 미착용
# # # # elif not h or not v or not m:
# # # #     print("✗ 미착용 항목 있음 - 진입 차단")

# # # # # (3) 착용 개수 세기 : True는 1, False는 0으로 계산된다
# # # # count = h + v + m
# # # # print(f"착용 {count}/3")
# # # # if count == 0:
# # # #     print("PPE 전혀 없음")

# # # # 목표: in 연산자로 작업자 명단·제한 구역·위반 키워드를 검사한다
# # # print("a")
# # # allowed = ["김안전", "이작업", "박관리"]
# # # restricted = ["A동 옥상", "고압설비실"]

# # # name = input("이름: ").strip()
# # # zone = input("구역: ").strip()

# # # # (1)(2) 명단과 구역 검사
# # # if name not in allowed:
# # #     print("✗ 미등록 작업자")
# # # elif zone in restricted:
# # #     print(f"⚠️ {zone}은 제한 구역 - 별도 허가 필요")
# # # else:
# # #     print(f"✓ {name}님 {zone} 진입 허용")

# # # # (3) 위반 키워드 탐지
# # # memo = input("현장 메모: ")
# # # if '굉음' or "누출" in memo:
# # #     print("🚨 긴급 키워드 감지")

# # score = 82

# # has_helmet = True

# # status = "위험" if score >= 70 else "정상"

# # mark = "v" if has_helmet else "x"

# # print(mark)

# # print(status)

# # 목표: 조건부 표현식으로 if-else를 한 줄로 줄인다

# score = int(input("점수: "))
# has_helmet = True

# # (1) 단순 변환
# status = "위험" if score >= 70 else "정상"
# print(f"상태: {status}")

# # (2) f-string 안에서
# print(f"헬멧: {'✓' if has_helmet else '✗'}")

# # (3) 1단까지만! 3갈래 이상은 if-elif 가 읽기 쉽다
# level = "높음" if score >= 70 else "낮음"
# print(f"위험도 {level}")
# 목표: 입력을 비었는지 → 형식 → 범위 순서로 검사한다

# (1) 이름 검증
# name = input("이름: ").strip()
# if not name:
#     print("⚠️ 비어 있음")
# elif len(name) > 4:
#     print(f"⚠️ 너무 김 ({len(name)}자)")
# elif len(name) < 2:
#     print("⚠️ 너무 짧음")
# else:
#     print(f"✓ '{name}' 등록 가능")

# # (2) 카메라 ID 검증 : CAM 으로 시작하는가
# cam = input("카메라 ID: ").strip().upper()
# if cam[:3] == "CAM":
#     print(f"✓ {cam} 확인")
# else:
#     print("⚠️ CAM으로 시작해야 함")

# # (3) 점수 범위 검증
# score = int(input("점수 (0-100): "))
# if 0 <= score <= 100:
#     print("✓ 정상 범위")
# else:
#     print("⚠️ 범위 밖 입력")
# name = input("이름: ").strip()
# has_id = input("출입증? ") == "y"
# hour = int(input("시각: "))
# allowed = ["김안전", "이작업", "박관리"]
# denial = ""
# if name not in allowed: denial = "미등록"
# elif not has_id: denial = "출입증 없음"
# elif not (6 <= hour < 22): denial = "야간"
# print("x " + denial if denial else "O 허가")

# score = int(input("위험 점수(0-100):"))

# if score >= 90:
#     grade, icon = "매우위험", "XXX"
# elif score >= 70:
#     grade, icon = "위험", "XX"
# elif score >= 50:
#     grade, icon = "주의", "##"
# else:
#     grade, icon = "정상", "OOO"
# print(f"{icon} {grade} {score}점")

# work_place = input("작업장소(열설비, 클린룸, 화학물질취급): ").strip()

# match work_place:
#     case "열설비":
#         print("방열복, 방열장갑, 보안면")
#     case "클린룸":
#         print("방진복, 무진 장갑, 전용 보안경")
#     case "화학물질취급":
#         print("내화학성 보호복, 내화학성 장갑, 방독마스크")
#     case _:
#         print("업데이트 필요")

# hour = int(input("시각(0-24): "))
# helmet = input("헬멧?(y/n) ").lower() == "y"
# risk = int(input("점수(0-100): "))
# factor = 1.0 if 9 <= hour < 18 else 1.3
# adjusted = risk * factor
# if not helmet: 
#     print("거부: PPE")
# elif adjusted >= 80: 
#     print(f"거부: {adjusted:.0f}")
# else: 
#     print(f"허가 ({adjusted:.0f})")

# allowed = ["김안전", "이작업", "박관리"]
# name = input("작업자 이름:")
# hour = int(input("시각(0-24): "))
# has_id_card = input("출입증(y/n)?: ").lower() == "y"
# helmet = input("헬멧?(y/n): ").lower() == "y"
# vest = input("안전조끼?(y/n): ").lower() == "y"
# risk_score = int(input("점수(0-100): "))
# denial = None
# if name not in allowed: 
#     denial = "미등록"
# elif not (6 <= hour < 22): 
#     denial = "야간 금지"
# elif not has_id_card:
#      denial = "출입증 미소지"
# elif not (helmet and vest): 
#     denial = "PPE 미착용"
# elif risk_score >= 80: 
#     denial = f"고위험 구역({risk_score}점)"

# if denial is None:
#     print("출입 가능")
# else:
#     print(f"출입금지-{denial}")

name = input("작업자 이름: ").strip()
helmet = input("안전모 착용? (y/n): ").strip().lower() == "y"
zone = input("작업 구역: ").strip()
high_zones = ["고소작업 구역", "크레인 작업반경", "낙하 위험구역"]
if not name:
    print("⚠ 이름 없음")
elif helmet:
    print(f"✅ {name} 착용 - 진입 허용")
elif zone in high_zones: 
    print(f"🚨 {name} 고위험 구역 안전모 착용 필수 - 진입금지")
else: 
    print(f"⚠ {name} 보호구 착용 후 출입")