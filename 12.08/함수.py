# def show_header():
#     print("=" * 16 + " 안전관제 시스템 v1.0 " + "=" * 16)

# show_header()

# # (2) 매개변수 1개 : 작업자 인사
# def greet_worker(name):
#     print(f"{name}님, 오늘도 안전한 하루 되세요")

# greet_worker("김안전")
# greet_worker("박관리")

# # (3) 숫자를 받는 함수
# def show_score(score):
#     print(f"현재 위험 점수: {score}점")

# show_score(45)
# show_score(82)

# # (4) 매개변수 3개 : 이벤트 로그
# def log_event(time, camera, event):
#     print(f"[{time}] {camera} : {event}")

# log_event("09:10", "CAM02", "보호구 미착용")
# log_event("10:20", "CAM01", "위험구역침범")

# (1) 계산해서 출력
# def calc_risk(base, violations, factor):
#     score = ( base + violations * 10 ) * factor
#     print(f"최종 위험 점수: {score}")

# calc_risk(20, 2, 1.5)

# # (2) 계산 과정까지 출력
# def calc_risk_detail(base, violations, factor):
#     penalty = violations * 10
#     before = base + penalty
#     final = before * factor
#     print(f"기본 점수: {base}")
#     print(f"PPE 위반: {violations}건 × 10점 = {penalty}")
#     print(f"가중 전 점수: {base} + {penalty} = {before}")
#     print(f"최종 위험 점수: {before} × {factor} = {final}")

# calc_risk_detail(20, 2, 1.5)

# # (3) 보호구별 점수 : 헬멧 30, 조끼 20, 마스크 10 (미착용일 때)
# def ppe_penalty(helmet, vest, mask):
#     total = 0
#     if not helmet:
#         total += 30
#     if not vest:
#         total += 20
#     if not mask:
#         total += 10
#     print(f"보호구 위반 점수: {total}점")

# ppe_penalty(True, False, False)

# (1) 숫자 반환
# from operator import truediv


# def add_risk(base, violations):
#     return base + violations * 10 

# # (2) 문자열 반환 : 90 매우위험 / 70 위험 / 50 주의 / 30 관심 / 정상
# def get_grade(score):
#     if score >= 90:
#         return "매우위험"
#     elif score >= 70:
#         return "위험"
#     elif score >= 50:
#         return "주의"
#     elif score >= 30:
#         return "관심"
#     return "정상"

# # (3) True/False 반환
# def is_dangerous(score):
#     return score >= 70


# # (4) 함수 결과를 다른 함수에 넘기기
# total = add_risk(40, 3)
# grade = get_grade(total)
# print(f"점수 {total} → {grade}, 위험? {is_dangerous(total)}")
# print(f"점수 25 → {get_grade(25)}, 위험? {is_dangerous(25)}")

# (1) 제목을 = 로 감싼 헤더
# def print_header(title):
#     print("=" * 40)
#     print(title)
#     print("=" * 40)

# # (2) 레벨별 아이콘 알림 : 위험 🚨 / 주의 ⚠️ / 그 외 ℹ️
# def print_alert(level, message):
#     if level == "위험":
#         icon = "🚨"
#     elif level == "주의":
#         icon = "⚠️"
#     else:
#         icon = "ℹ️"
#     print(f"{icon} [{level}] {message}")

# # (3) 작업자 카드
# def print_worker_card(name, wid, score):
#     print("+" + "-" * 28 + "+")
#     print(f"  {name} ({wid})")
#     print(f"  안전 점수: {score}점")
#     print("+" + "-" * 28 + "+")

# print_header("일일 안전 점검")
# print_alert("위험", "PPE 미착용 감지 - CAM03")
# print_alert("정보", "점검 완료")
# print_worker_card("김안전", "001", 50)


# # (1) 기준 이상 개수 세기
# def count_danger(scores, limit):
#     count = 0
#     for s in scores:
#         if s >= limit:
#             count += 1
#     return count

# # (2) 미착용자 이름 목록 : 이름과 착용 여부가 짝
# def find_missing(names, helmets):
#     missing = []
#     for name, ok in zip(names, helmets):
#         if not ok:
#             missing.append(name)
#     return missing

# # (3) 평균
# def average(scores):
#     return sum(scores) / len(scores)
# scores = [78, 65, 92, 45, 70]
# names = ["김안전", "이작업", "박관리"]
# helmets = [True, False, False]
# print(f"70점 이상 {count_danger(scores, 70)}명, 80점 이상 {count_danger(scores, 80)}명")
# print(f"헬멧 미착용: {find_missing(names, helmets)}")
# print(f"평균 {average(scores):.1f}점")

# # (1) 기준값 기본 70
# def is_dangerous(score, limit = 70):
#     return score >= limit

# # (2) 보호구 기본값은 착용(True) : 안 쓴 것만 알려 준다
# def check_ppe(helmet=True, vest=True, mask=True):
#     missing = []
#     if not helmet:
#         missing.append("헬멧")
#     if not vest:
#         missing.append("조끼")
#     if not mask:
#         missing.append("마스크")
#     return missing

# # (3) 알림 : 기본 레벨 "주의"
# def alert(message, level="주의"):
#     print(f"[안전관제] {level}: {message}")

# print(is_dangerous(75), is_dangerous(75, 80))
# print(check_ppe(), check_ppe(vest=False))
# alert("점검 시작")
# alert("화재 감지", "비상")

# # 슬라이드 18. 실습 - 키워드 인수로 함수 호출
# def log(time, camera, event, score, worker):
#     print(f"[{time}] {camera} {worker} - {event} ({score}점)")

# # (1) 위치 인수 : 순서를 정확히
# log("09:15", "CAM03", "PPE미착용", 72, "이작업")

# # (2) 키워드 인수 : 순서가 달라도 된다
# log(worker="김안전", score=45, event="정상", camera="CAM01", time="10:15")

# # (3) 기본값 None + 있을 때만 출력
# def alert(message, level="주의", camera=None, time=None):
#     text = f"⚠️ [{level}] {message}"
#     if camera is not None:
#         text += f" / {camera}"
#     if time is not None:
#         text += f" / {time}"
#     print(text)

# alert("조끼 미착용")
# alert("낙상 감지", level="위험", camera = "CAM02")
# alert("점검 완료", time="18:00")

# # (1) 작업자 n명 인사
# def greet_workers(*names):
#     print(f"총 {len(names)}명 점검 시작")
#     for name in names:
#         print(f"  {name}님, 안전한 하루 되세요")

# greet_workers("김안전", "이작업")
# greet_workers("박관리", "정안전", "최현장")

# # (2) 팀 이름 + 점수 n개
# def calc_team_score(team, *scores):
#     avg = sum(scores) / len(scores)
#     print(f"{team}: 평균 {avg:.1f}, 최고 {max(scores)}, 최저 {min(scores)}")

# calc_team_score("A팀", 78, 65, 92)
# calc_team_score("B팀", 85, 70)

# # (3) 알림 설정 : 기본 설정에 받은 옵션만 덮어쓴다
# def configure_alert(**kwargs):
#     settings = {"threshold": 70, "sound": True, "repeat": 1}
#     for key, value in kwargs.items():
#         settings[key] = value
#     print(settings)

# configure_alert()
# configure_alert(threshold=80, repeat=3)

# (1) 세 값 반환
# def calc_stats(*scores):
#     avg = sum(scores) / len(scores)
#     return avg, max(scores), min(scores)

# avg, high, low = calc_stats(10, 20, 30)
# print(f"평균 {avg:.1f}, 최고 {high}, 최저 {low}")

# # (2) 결과와 오류를 함께 : 성공 (값, None) / 실패 (None, 메시지)
# def check_score(score):
#     if 0 <= score <= 100:
#         return score, None
#     return None, "범위 밖 점수"

# for s in [85, 150]:
#     value, err = check_score(s)
#     if err:
#         print(f"{s}: 오류 - {err}")
#     else:
#         print(f"{s}: 정상 값 {value}")

# THRESHOLD = 70

# (1) 지역 변수는 함수 안에서만
# def judge(score):
#     inside = score >= THRESHOLD
#     return inside

# print(judge(80))
# # print(inside)                 # 주석을 풀면 NameError

# # (2) global 없이 바꾸려 하면? → 함수 안에 새 지역 변수가 생길 뿐
# count = 0
# def add_wrong():
#     count = 100
# add_wrong()
# print(f"global 없이: {count}")

# # (3) global로 바꾸기 (권장하지 않음)
# def add_global():
#     global count
#     count += 1
# add_global()
# print(f"global 사용: {count}")

# # (4) 권장 : 값을 받아서 돌려준다
# def add_return(c):
#     return c + 1
# count = add_return(count)
# print(f"return 사용: {count}")

# (1) 한 줄 docstring
# def is_dangerous(score):
#     """점수가 70점 이상인지 판별한다."""
#     return score >= 70

# # (2) 여러 줄 docstring : Args / Returns
# def calc_team_stats(*scores):
#     """팀 점수의 평균과 최고 점수를 계산한다.

#     Args:
#         scores: 점수 리스트
#     Returns:
#         (평균, 최고 점수) 튜플
#     """
#     return sum(scores) / len(scores), max(scores)

# # (3) 확인
# help(is_dangerous)
# print(calc_team_stats.__doc__)
# print(calc_team_stats(60, 70, 90))

# workers = [("김안전", 78, "A팀"), ("이작업", 92, "B팀"),
#            ("박관리", 65, "A팀"), ("정안전", 85, "B팀")]

# # (1) 점수 높은 순
# by_score = sorted(workers, key=lambda w: w[1], reverse=True)
# print("점수순:", [w[0] for w in by_score])

# # (2) 이름순 / 팀순
# by_name = sorted(workers, key=lambda w: w[0])
# print("이름순:", [w[0] for w in by_name])

# # (3) 위험 1순위 작업자
# top = by_score[0]
# print(f"최우선 점검: {top[0]} ({top[1]}점, {top[2]})")

# ■ 문제  전역 변수를 바꾸는 add_event_old를 순수 함수로 다시 만들어라.
# ■ 데이터  Before 코드 (global total_score, event_count) / scores = [45, 82, 67, 90]
# ■ 만들 함수
#    ① add_event(score, total, count) → (새 합계, 새 건수)
#    ② average(total, count) → 평균, 건수가 0이면 0
#    ③ show_status(total, count) → 출력만 담당
# ■ 출력  "이벤트 ○건, 합계 ○, 평균 ○" / "빈 기록 평균: ○"
# ■ 출력 예
#    이벤트 4건, 합계 284, 평균 71.0
#    빈 기록 평균: 0
#
# [힌트] 막히면 하나씩 보세요
#   • 순수 함수는 global 없이 받은 값으로만 계산한다
#   • 두 값 돌려주기 → return total + score, count + 1
#   • 받을 때 → total, count = add_event(s, total, count)
#   • 0으로 나누기 전에 → if count == 0: return 0
#   • 계산과 출력을 나눈다 → print는 show_status 안에만

# Before : 전역 변수를 바꾸는 함수
# total_score = 0
# event_count = 0
# def add_event_old(score):
#     global total_score, event_count
#     total_score += score
#     event_count += 1

# scores = [45, 82, 67, 90]

# # 여기에 코드를 작성하세요

# def add_event(score, total, count):
#     return total + score, count + 1

# def average(total, count) :
#     if count == 0:
#         return 0
#     return total / count

# def show_status(total, count):
#     avg = average(total, count)
#     print(f"이벤트 {count}건, 합계 {total}, 평균 {avg:.1f}")

# total = 0
# count = 0
# for s in scores:
#     total, count = add_event(s, total, count)

# show_status(total, count)
# print(f"빈 기록 평균: {average(0, 0)}")

# ■ 문제  작업자 3명의 보호구·기본 점수·가중치로 알림 문장을 만들어라.
# ■ 데이터  workers = [(이름, 카메라, 헬멧, 조끼, 마스크, 기본 점수, 가중치), ... 3명]
# ■ 만들 함수
#    ① check_ppe(helmet, vest, mask) → (미착용 개수, 미착용 이름 리스트)
#    ② calc_risk(base, missing_count, factor=1.0) → (기본 + 미착용 × 15) × 가중치
#    ③ get_grade(score) → 90↑ 매우위험 / 70↑ 위험 / 50↑ 주의 / 정상
#    ④ make_alert(name, camera, score, grade, missing) → 알림 문자열 반환
# ■ 출력 예
#    [정상] 김안전 @ CAM01 | 20점 | 미착용: 없음
#    [매우위험] 이작업 @ CAM03 | 105점 | 미착용: 헬멧, 마스크
#    [주의] 박관리 @ CAM02 | 54점 | 미착용: 조끼
#
# [힌트] 막히면 하나씩 보세요
#   • 함수 하나는 한 가지 일만, print는 마지막 한 곳
#   • 일곱 값을 한 번에 → for name, cam, h, v, m, base, factor in workers:
#   • 앞 함수의 결과를 다음 함수의 인수로 넘긴다
#   • 미착용 문장 → ", ".join(missing), 비었으면 "없음" (3일차 삼항)
#   • 점수는 {score:.0f}로 소수점 없이

# (이름, 카메라, 헬멧, 조끼, 마스크, 기본 점수, 시간대 가중치)
# workers = [("김안전", "CAM01", True, True, True, 20, 1.0),
#            ("이작업", "CAM03", False, True, False, 40, 1.5),
#            ("박관리", "CAM02", True, False, True, 30, 1.2)]

# # 여기에 코드를 작성하세요

# def check_ppe(helmet, vest, mask):
#     missing = []
#     if not helmet:
#         missing.append("헬멧")
#     if not vest:
#         missing.append("조끼")
#     if not mask:
#         missing.append("마스크")
#     return len(missing), missing

# def calc_risk(base, missing_count, factor = 1.0):
#     return (base + missing_count * 15) * factor

# def get_grade(score):
#     if score >= 90:
#         return "매우 위험"
#     elif score >= 70:
#         return "위험"
#     elif score >= 50:
#         return "주의"
#     return "정상"

# def make_alert(name, camera, score, grade, missing):
#     missing_text = ", ".join(missing) if missing else "없음"
#     return f"[{grade}] {name} @ {camera} | {score:.0f}점 | 미착용: {missing_text}"

# for name, cam, h, v, m, base, factor in workers:
#     missing_count, missing_list = check_ppe(h, v, m)
#     score = calc_risk(base, missing_count, factor)
#     grade = get_grade(score)
#     alert = make_alert(name, cam, score, grade, missing_list)
#     print(alert)

# ■ 문제  문자열 점수를 함수 체인으로 검사·보정·판정하고 등급별로 세어라.
# ■ 데이터  raw = ["85", " 42 ", "", "120", "-5", "63"]
# ■ 만들 함수 (앞 함수의 결과가 다음 함수의 입력)
#    ① parse_score(text) → 공백 제거 후 (정수, None), 빈 값이면 (None, "빈 값")
#    ② normalize(score) → 0 미만은 0, 100 초과는 100
#    ③ to_grade(score) → 70↑ 위험 / 50↑ 주의 / 정상
#    ④ process(text) → (점수, 등급, 오류)  ①~③을 차례로 부른다
#    ⑤ process_all(texts) → 한 건씩 출력하고 {등급: 개수} 반환
# ■ 출력 예 (일부)
#      '' → 오류: 빈 값
#      '120' → 100점 위험
#    등급별: {'위험': 2, '정상': 2, '주의': 1}
#
# [힌트] 막히면 하나씩 보세요
#   • 22번 check_score처럼 (값, 오류)를 함께 돌려준다
#   • 오류면 return None, None, err 로 바로 끝낸다
#   • process_all에서 오류면 출력하고 continue
#   • 등급별 개수는 카운터 패턴 d[k] = d.get(k, 0) + 1
#   • 함수마다 따로 불러 확인한 뒤 연결한다 (normalize(120) → 100?)

# raw = ["85", " 42 ", "", "120", "-5", "63"]

# # 여기에 코드를 작성하세요

# def parse_score(text):
#     cleaned = text.strip()
#     if not cleaned:
#         return None, "빈 값"
#     else:
#         return int(cleaned), None

# def normalize(score):
#     if score < 0:
#         return 0
#     elif score > 100:
#         return 100
#     return score

# def to_grade(score):
#     if score > 70:
#         return "위험"
#     elif score > 50:
#         return "주의"
#     return "정상"

# def process(text):
#     score, err = parse_score(text)
#     if err:
#         return None, None, err

#     norm_score = normalize(score)
#     grade = to_grade(norm_score)
#     return norm_score, grade, None

# def process_all(texts):
    
#     grade_counts = {}
#     for t in texts:
#         score, grade, err = process(t)
#         if err:
#             print(f"{t!r} -> 오류: {err}")
#             continue
#         print(f"{t!r} -> {score}점 {grade}")
#         grade_counts[grade] = grade_counts.get(grade, 0) + 1
#     return grade_counts

# counts = process_all(raw)
# print(f"등급별: {counts}")

# ■ 문제  카메라별 프레임 감지 기록과 이벤트로 일일 요약을 만드는 함수 4개를 작성하라.
# ■ 데이터  cams = {카메라: ("O/X 20프레임 문자열", [{"type": 유형}, ...])} 2대
# ■ 만들 함수
#    ① count_violations(detections) → X 프레임 수
#    ② find_alert_frames(detections, n=3) → X가 n번 연속된 순간의 프레임 번호 리스트
#    ③ count_by(events, key) → {key 값: 건수}
#    ④ summarize(name, detections, events) → 요약 3줄을 리스트로 반환 (①~③ 사용)
# ■ 출력 예 (일부)
#    [CAM03] 위반 7/20프레임 (35%)
#      연속 알림 프레임: [3, 13]
#    CAM03 2연속 기준: [2, 12]
# ■ 제출  safety_note/day07/note_functions.py 저장 → commit·push
#
# [힌트] 막히면 하나씩 보세요
#   • ①은 4일차 프레임 카운터를 그대로 함수 안으로
#   • ②는 4일차 연속 알림: X면 streak += 1, 아니면 0
#   • streak == n인 순간에만 기록 → 한 구간에서 한 번만
#   • 프레임 번호는 1부터 → frame = i + 1
#   • ③은 6일차 카운터 패턴, 키 이름을 매개변수로 받는다

# 저장 위치: safety_note/day07/note_functions.py
# 카메라: (프레임별 감지 O=착용 X=미착용, 이벤트 목록)
cams = {
    "CAM01": ("OOOXOOXXXOOOOXXOOOOO",
              [{"type": "PPE미착용"}, {"type": "정상"}, {"type": "PPE미착용"}]),
    "CAM03": ("XXXXOOOOOOXXXOOOOOOO",
              [{"type": "위험구역침범"}, {"type": "PPE미착용"}]),
}

# 여기에 코드를 작성하세요

def count_violations(detections):
    count = 0
    for d in detections:
        if d == "X":
            count += 1
    return count

def find_alert_frames(detections, n=3):
    alerts = []
    streak = 0
    for i, d in enumerate(detections):
        if d == "X":
            streak += 1
            if streak == n:
                alerts.append(i+1)
        else:
            streak = 0
    return alerts

def count_by(events, key):
    counts = {}
    for event in events:
        val = event[key]
        counts[val] = counts.get(val, 0) + 1
    return counts

def summarize(name, detections, events):
    total = len(detections)
    violations = count_violations(detections)
    rate = violations / total * 100
    alerts = find_alert_frames(detections)
    by_type = count_by(events, "type")

    return[
        f"[{name}] 위반 {violations}/{total}프레임 ({rate:.0f}%)",
        f"  연속 알림 프레임: {alerts}",
        f"  유형별 건수: {by_type}",
    ]

for cam_name, (detections, events) in cams.items():
    for line in summarize(cam_name, detections, events):
        print(line)

print(f"CAM03 2연속 기준: {find_alert_frames(cams['CAM03'][0], 2)}")