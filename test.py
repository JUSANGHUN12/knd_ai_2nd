# # # # 목표: 여러 조건을 and·or·not으로 조합해 작업 가능 여부를 판단한다

# # # danger = 75          # 이 점수 미만이면 점수 조건 통과
# # # work_start = 9       # 근무 시작 (포함)
# # # work_end = 18        # 근무 종료 (미포함, 18시는 시간 외)


# # # def judge(name, helmet, vest, gloves, score, hour):
# # #     """PPE 3종, 점수, 시각으로 작업 가능 여부를 판단한다."""
# # #     print("=" * 44)
# # #     print(f"[{name}]")

# # #     # STEP 1. 작업자 상태
# # #     print(f"안전모: {helmet}, 조끼: {vest}, 장갑: {gloves}")
# # #     print(f"점수: {score}, 시각: {hour}시")

# # #     # STEP 2. 단계별 조건
# # #     all_ppe = helmet and vest and gloves
# # #     any_off = (not helmet) or (not vest) or (not gloves)
# # #     score_ok = score < danger
# # #     in_hours = work_start <= hour < work_end

# # #     # 종합: 3종 모두 착용, 미착용 없음, 점수 안전, 근무시간
# # #     can_work = all_ppe and (not any_off) and score_ok and in_hours

# # #     print(f"all_ppe (3종 모두 착용): {all_ppe}")
# # #     print(f"any_off (하나라도 미착용): {any_off}")
# # #     print(f"점수 안전 ({danger} 미만): {score_ok}")
# # #     print(f"근무시간 ({work_start}~{work_end - 1}시): {in_hours}")
# # #     print(f"작업 가능: {can_work}")
# # #     return can_work


# # # # STEP 3. 시나리오 3개
# # # # 1) 모두 OK  2) 일부 미착용  3) 시간 외
# # # results = [
# # #     judge("모두 OK", helmet=True, vest=True, gloves=True, score=40, hour=10),
# # #     judge("일부 미착용", helmet=True, vest=False, gloves=True, score=40, hour=10),
# # #     judge("시간 외", helmet=True, vest=True, gloves=True, score=40, hour=20),
# # # ]

# # # print("=" * 44)
# # # print(f"테스트 결과: {results}")
# # # print(f"기대값 [True, False, False] 일치: {results == [True, False, False]}")

# camera_id = "CAM03"
# print(camera_id[0])
# print(camera_id[1])

# # STEP 1: 표준 형식 분리 - 연/월/일/시/분/초
# time = "2026-04-30 09:15:23"
# year = time[0:4]      # 2026
# month = time[5:7]     # 04
# day = time[8:10]      # 30
# hour = time[11:13]    # 09
# minute = time[14:16]  # 15
# second = time[17:19]  # 23
# print(f"STEP 1: {year}년 {month}월 {day}일 {hour}시 {minute}분 {second}초")

# # STEP 2: 음수 인덱스 - [:21]=시각, [22:]=메시지, [-4:]=끝
# log = "[2026-04-30 09:15:23] 시스템_정상"

# timestamp = log[:21]  # [2026-04-30 09:15:23]
# message = log[22:]    # SYSTEM_OK
# end_part = log[-2:]   # M_OK

# print(f"STEP 2: 시각={timestamp}, 메시지={message}, 끝={end_part}")

# # STEP 3: 스텝 활용 - [::-1] 역순, [::2] 2글자씩
# reversed_time = time[::-1]  # 32:51:90 03-40-6202
# step_two = time[::2]        # 22-43 91:3

# print(f"STEP 3: 시각 역순={reversed_time}, 시각 2글자씩={step_two}")
name = "abc"
name.upper()
print(name)