# # 아래 [조건]을 읽고 ____ 자리를 채우세요.

# #

# # [조건]

# # ① 명단 workers의 전체 인원을 "전체: ○명"으로 출력

# # ② 인덱싱으로 첫 번째와 마지막 작업자를 "첫: ○, 마지막: ○"으로 출력

# # (마지막은 길이를 몰라도 꺼낼 수 있는 번호로)

# # ③ for로 모든 작업자를 " - 이름" 형식으로 출력

# # ④ 2번 자리 작업자를 "김관리"로 바꾼 뒤 명단 전체 출력

# #

# # 확인: 2번 자리는 세 번째 사람이다 (번호는 0부터)

# workers = ["김안전", "이작업", "박관리", "정안전"]

# print(f"전체: {len(workers)}명")

# # (2) 인덱싱으로 한 명씩

# print(f"첫: {workers[0]}, 마지막: {workers[-1]}")

# print(f"두 번째: {workers[1]}")

# # (3) for로 전체 출력

# for w in workers:

#  print(f" - {w}")

# # (4) 값 수정 : 2번 자리 작업자 교체

# workers[1] = "김관리"

# print(workers)

# 슬라이드 7. 실습 - 슬라이싱으로 마지막 5건 추출 (학생용)
#
# [조건]
#   ① 이벤트 6건 중 처음 3건을 first_3에
#   ② 마지막 5건을 recent_5에 (뒤에서부터 세는 번호 사용)
#   ③ 최근 것부터 거꾸로 정렬된 목록을 reversed_e에
#   ④ 최근 5건은 한 줄에 하나씩, 가장 최근 이벤트는 따로 출력
#
#   확인: 슬라이싱 뒤에도 원본 개수는 6건 그대로

# events = ["09:05 CAM01 정상", "09:18 CAM03 위험",
#           "09:25 CAM02 정상", "09:30 CAM01 PPE미착용",
#           "09:45 CAM04 정상", "10:00 CAM02 위험구역"]

# first_3 = events[:3]       
# recent_5 = events[-5:]      
# reversed_e = events[::-1]  
     
# print("처음 3건:", first_3)
# print("최근 5건:")
# for e in recent_5:
#     print(e)
# print("가장 최근:", reversed_e[0])
# print("원본 개수:", len(events))   
# 슬라이드 9. 실습 - in으로 명단 검색하기
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
#   ① 이름을 입력받아 등록 명단에 있으면 "✓ 이름: 등록", 없으면 "✗ 이름: 미등록"
#   ② CAM03이 활성 카메라 목록에 없으면 "⚠️ CAM03 꺼져 있음"
#   ③ 들어온 이벤트 중 위험 키워드 목록에 있는 것만 "⚠️ 이벤트" 출력
#
#   확인: 김안전 / 홍길동 두 번 실행, ③은 낙상감지·PPE미착용 2건

# registered = ["김안전", "이작업", "박관리"]
# active_cams = ["CAM01", "CAM02", "CAM04"]
# danger_kw = ["위험감지", "낙상감지", "PPE미착용"]

# # (2) 작업자 등록 여부
# target = input("이름: ").strip()
# if target in registered:
#     print(f"✓ {target}: 등록")
# else:
#     print(f"✗ {target}: 미등록")

# # (3) 카메라 활성 여부
# cam = "CAM03"
# if cam not in active_cams:
#     print(f"⚠️ {cam} 꺼져 있음")

# # (4) 들어온 이벤트 일괄 분류
# incoming_events = ["정상", "낙상감지", "정상", "PPE미착용"]
# for e in incoming_events:
#     if e in danger_kw:
#         print(f"⚠️ {e}")

# 슬라이드 11. 실습 - append·pop으로 이벤트 큐 만들기
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
#   ① 빈 큐에 이벤트 2건을 끝에 차례로 추가
#   ② "[긴급] 화재감지"는 맨 앞(0번)에 끼워 넣기
#   ③ 다른 카메라 이벤트 2건 묶음을 한 번에 이어 붙이기
#   ④ "대기 ○건: [...]" 출력
#   ⑤ 맨 앞 이벤트를 꺼내 "처리: ○" 출력 후 "남은 ○건"
#
#   확인: 처리되는 것은 [긴급] 화재감지, 남은 건수는 4건

# queue = []
# queue.append("09:05 CAM01 정상")
# queue.append("09:15 CAM03 위험")

# # (2) 긴급 이벤트는 맨 앞에
# queue.insert(0, "[긴급] 화재감지")

# # (3) 다른 카메라 묶음 합치기
# queue.extend(["09:40 CAM05 정상", "09:42 CAM06 정상"])
# print(f"대기 {len(queue)}건:", queue)

# # (4) 앞에서부터 꺼내 처리
# first = queue[0]
# queue.pop(0)
# print("처리:", first)
# print(f"남은 {len(queue)}건")

# 슬라이드 13. 실습 - remove·pop으로 안전 삭제하기
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
# ① "박관리", "홍길동"을 차례로 지우되, 명단에 있을 때만 지운다
# 있으면 "○ 삭제", 없으면 "○ 없음"
# ② 처리 큐가 빌 때까지 앞에서부터 하나씩 꺼내 "처리: ○" 출력
# ③ 로그 0번을 del로 지우고 출력, clear로 모두 지우고 출력
#
# 확인: 없는 값을 그냥 remove하면 ValueError가 난다

# workers = ["김안전", "이작업", "박관리"]

# # (1) 없는 값을 지우면 에러 → in으로 먼저 확인
# for target in ["박관리", "홍길동"]:
#  if target in workers:
#     workers.remove(target)
#     print(f"{target} 삭제")
# else:
#     print(f"{target} 없음")
#     print(workers)

# # (2) pop으로 처리 큐 비우기
# queue = ["A", "B", "C"]
# while len(queue) > 0:
#     a = queue.pop(0)    
#     print(f"처리: {a}")

# # (3) del과 clear
# logs = ["로그1", "로그2", "로그3"]
# del logs[0]
# print(logs)
# logs.clear()
# print(logs)

# 슬라이드 15. 실습 - 검색 메서드 활용하기
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
#   ① count는 완전히 같은 값만 센다는 것을 확인 ("정상" → 0)
#   ② "정상"이 들어 있는 이벤트 수를 for + in으로 세어 "정상 ○건"
#   ③ "09:15 위험"의 첫 위치를 index로 찾아 "첫 위험: ○번"
#   ④ 카메라 로그에서 CAM01~03 각각의 등장 횟수를 "CAM○○: ○회"
#
#   확인: 정상 2건, 첫 위험 1번, CAM01 2회

# events = ["09:00 정상", "09:15 위험",
#           "09:30 정상", "09:45 PPE미착용"]

# # (1) count는 '완전히 같은' 것만 센다
# print(events.count("정상"))         # 0 : "09:00 정상"과 "정상"은 다르다

# # (2) 부분 일치는 for + in 으로
# normal = 0
# for e in events:
#     if "정상" in e:
#         normal += 1
# print(f"정상 {normal}건")

# # (3) index로 첫 위치
# print(f"첫 위험: {events.index("09:15 위험")}번")

# # (4) 카메라별 발생 횟수
# cam_logs = ["CAM01", "CAM03", "CAM01", "CAM02"]
# for cam in ["CAM01", "CAM02", "CAM03"]:
#     print(f"{cam}: {cam_logs.count(cam)}회")

# 슬라이드 17. 실습 - sorted로 점수 정렬하기
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
# ① sorted로 오름차순 asc, 내림차순 desc를 새로 만든다
# ② 원본 scores가 그대로인지 출력해서 확인
# ③ 내림차순에서 상위 3개 top_3를 슬라이싱으로
# ④ 평균을 소수점 첫째 자리까지 출력
# ⑤ 이름 명단은 sort로 원본을 직접 정렬
#
# 확인: 상위 3 [92, 88, 85]

# scores = [78, 85, 65, 92, 70, 88, 73]

# # (1) sorted : 새 리스트
# asc = sorted(scores)                    # 오름차순 새 리스트
# desc = sorted(scores, reverse=True)     # 내림차순 새 리스트
# print(asc)
# print(desc)
# print("원본:", scores)

# # (2)(4) 상위·하위 3개
# top_3 = desc[0:3]
# bottom_3 = desc[-3:]
# print(f"상위 3: {top_3}, 하위 3: {bottom_3}")
# print(f"평균: {sum(scores) / len(scores):.1f}")

# # (3) 이름 정렬
# names = ["정안전", "김안전", "박관리"]
# names.sort()
# print(names)

# 슬라이드 19. 실습 - 70점 이상 작업자 추출
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
#   ① 70점 이상만 고르기: 반복문 버전과 컴프리헨션 버전 결과가 같아야 한다
#   ② 모든 점수에 +5 보너스를 더한 새 리스트
#   ③ 이름 중 "김"으로 시작하는 사람만 고르기 (첫 글자 인덱싱)
#
#   확인: 70점 이상 5개, 김씨 2명

# scores = [78, 85, 65, 92, 70, 60, 95, 55]

# # (2) 반복문 vs 컴프리헨션 : 같은 결과
# high_loop = []
# for s in scores:
#     if s >= 70:
#         high_loop.append(s)
# high = [s for s in scores if s >= 70]
# print(high_loop)
# print(high)

# # (3) 변환 : 모두 +5 보너스
# bonus = [s + 5 for s in scores]
# print(bonus)

# # (4) 이름 처리 : 김씨만
# workers = ["김안전", "박관리", "김작업", "이점검"]
# kim = [w for w in workers if w[0] == "김"]
# print(kim)

# # (5) 스코어 바꾸기
# # scores 에서 70점이 넘으면 '합격', 미만이면 '불합격'으로 값을 변경

# results = ["합격" if s >= 70 else "불합격" for s in scores]
# print(results)

# 슬라이드 21. 실습 - 카메라×시간 매트릭스
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
#   ① 카메라 3대 × 시간 5칸 점수표를 표 형식으로 출력
#   ② 카메라별 평균: 한 줄(행)을 꺼내 평균, 소수점 첫째 자리
#   ③ 시간대별 합계: 같은 칸(열)을 카메라마다 더한다
#
#   확인: CAM03 평균 41.6, 13시 합계 231

# scores = [[15, 22, 18, 35, 78],   # CAM01
#           [10, 15, 12, 28, 65],   # CAM02
#           [20, 30, 25, 45, 88]]   # CAM03
# cams = ["CAM01", "CAM02", "CAM03"]
# hours = ["09시", "10시", "11시", "12시", "13시"]

# # (2) 표 형식 출력
# header = "     "
# for h in hours:
#     header += f" {h}"
# print(header)
# for i in range(len(scores)):
#     line = cams[i]
#     for v in scores[i]:
#         line += f" {v:>3}"
#     print(line)

# # (3) 카메라별 평균 (줄 단위)
# for i in range(len(scores)):
#     row = scores[i]
#     print(f"{cams[i]}: 평균 {sum(row) / len(row):.1f}")

# # (4) 시간대별 합계 (칸 단위)
# for j in range(len(hours)):
#     total = 0
#     for i in range(len(scores)):
#         total += scores[i][j]
#     print(f"{hours[j]} 합계 {total}")

# for i in range(len(cams)):
#     total = 0
#     for j in range(len(hours)):
#         total += scores[i][j]
#     print(f"{cams[i]} 합계 {total}")

# 슬라이드 23. 실습 - 참조와 복사 확인하기
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
#   ① b = a 로 만든 b에 추가하면 a도 바뀌는지 확인
#   ② 세 가지 방법으로 a를 복사: 슬라이싱 / list() / .copy()
#      c1에 99를 추가해도 a는 그대로인지 확인
#   ③ 기본 명단 base를 지키면서 오늘 투입 명단 today만 복사해서
#      "이작업"을 빼고 둘 다 출력
#
#   확인: 기본 명단에는 이작업이 남아 있어야 한다

# a = [1, 2, 3]
# b = a
# b.append(4)
# print(a, b)          # 둘 다 바뀐다

# # (2) 복사 세 가지
# c1 = a[:]
# c2 = list(a)
# c3 = a.copy()
# c1.append(99)
# print(a, c1, c2, c3)  # a는 그대로

# # (3) 원본 명단을 지키며 오늘 투입 명단만 바꾸기
# base = ["김안전", "이작업", "박관리"]
# today = base.copy()
# today.remove("이작업")
# print("기본 명단:", base)
# print("오늘 투입:", today)

# 슬라이드 26. 실습 - (x, y) ROI 4꼭짓점 다루기 
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
#   ① ROI 네 꼭짓점을 (x, y) 튜플로 만든다 (왼쪽 위는 (100, 100))
#   ② 폭 = 오른쪽 위 x - 왼쪽 위 x, 높이 = 왼쪽 아래 y - 왼쪽 위 y
#   ③ 꼭짓점 4개를 리스트로 묶어 하나씩 출력
#   ④ 튜플은 고칠 수 없으니 왼쪽 위를 (0, 100)으로 새로 만든다
#
#   확인: 폭 200, 높이 150

# top_left = (100, 100)
# top_right = (300, 100)
# bottom_left = (100, 250)
# bottom_right = (300, 250)

# width = top_right[0] - top_left[0]
# height = bottom_left[1] - top_left[1]
# print(f"폭: {width}, 높이: {height}")

# # (2) 꼭짓점 4개를 리스트로 묶기
# corners = [top_left, top_right, bottom_right, bottom_left]
# for c in corners:
#     print(c)

# # (3) 튜플은 못 바꾼다 → 새 튜플을 만든다
# # top_left[0] = 0          # 주석을 풀면 TypeError
# top_left = (0, top_left[1])
# print("새 왼쪽 위:", top_left)

# 슬라이드 28. 실습 - 튜플 언패킹으로 값 받기
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
#   ① 점수 리스트의 최저·최고를 한 줄로 두 변수에 받는다
#   ② a, b 두 값을 한 줄로 서로 바꾼다
#   ③ (이름, 점수) 튜플 리스트를 for에서 바로 두 변수로 풀어 "이름: 점수"
#   ④ 꼭짓점 좌표를 for x, y 로 풀어 "(x, y)" 출력
#
#   확인: ② 실행 후 a는 CAM02

# scores = [78, 85, 65, 92]
# mn, mx = (max(scores), min(scores))
# print(f"최저 {mn}, 최고 {mx}")

# # (2) 두 값 바꾸기
# a, b = "CAM01", "CAM02"
# b, a = a, b
# print(a, b)

# # (3) (이름, 점수) 리스트 순회
# worker_data = [("김안전", 78), ("이작업", 85)]
# for name, score in worker_data:
#     print(f"{name}: {score}")

# # (4) 꼭짓점 좌표 순회
# corners = [(100, 100), (300, 100), (300, 250), (100, 250)]
# for x, y in corners:
#     print(f"({x}, {y})")

    # 슬라이드 29. 실습 - 이벤트 추가·검색·정렬·삭제 종합
# 코딩테스트 형식 문제입니다. 데이터만 주어지고 나머지는 직접 작성합니다.
#
# ■ 문제  이벤트 목록에 새 이벤트를 넣고, 시간 순으로 정리한 뒤 검색·삭제·통계를 차례로 출력하라.
# ■ 데이터  events = ["09:15 CAM03 위험", "09:00 CAM01 정상"]
# ■ 처리 순서
#    ① "10:15 CAM02 정상", "09:40 CAM01 위험"을 끝에 추가
#    ② 시간 순으로 정렬해 "시간 순: [...]" 출력
#    ③ "위험"이 들어간 것만 골라 "위험: [...]" 출력
#    ④ "정상"이 들어간 것을 빼고 "정상 제외: [...]" 출력
#    ⑤ "남은 ○건 중 CAM01 ○건" 출력
# ■ 출력 예 (마지막 줄)
#    남은 2건 중 CAM01 1건
#
# [힌트] 막히면 하나씩 보세요
#   • 추가는 append, 시간 순 정렬은 sort()
#   • 문자열이 "09:00"처럼 시각으로 시작해서 그냥 정렬해도 시간 순
#   • 골라내기는 컴프리헨션 [e for e in events if 조건]
#   • 빼기는 조건을 반대로 → "정상" not in e
#   • CAM01 건수는 고른 리스트의 len()

# events = ["09:15 CAM03 위험", "09:00 CAM01 정상"]
# events.append("10:15 CAM02 정상")
# events.append("09:40 CAM01 위험")
# events.sort()
# print(f"시간 순: {events}")
# danger = [e for e in events if "위험" in e]
# print(f"위험만: {danger}")

# not_normal = [e for e in events if "정상" not in e]
# print(f"정상 제외: {not_normal}")

# cam01 = [e for e in events if "CAM01" in e]
# print(f"남은 {len(not_normal)}건 중 CAM01 건수: {len(cam01)}건")

# 슬라이드 30. 실습 - 위험구역 좌표와 작업자 명단
# 코딩테스트 형식 문제입니다. 데이터만 주어지고 나머지는 직접 작성합니다.
#
# ■ 문제  작업자 위치 명단을 돌며 위험구역 안에 있는 사람을 찾고, 구역 안 인원을 요약하라.
# ■ 데이터  zone = ((100, 100), (300, 100), (300, 250), (100, 250))  ← 바뀌면 안 되니 튜플
#           positions = [("김안전", 180, 200), ("이작업", 350, 120), ("박관리", 120, 240)]
# ■ 처리 순서
#    ① 새 작업자 ("정안전", 250, 90)을 명단에 추가
#    ② 왼쪽 위 zone[0], 오른쪽 아래 zone[2]를 x1, y1 / x2, y2로 풀기
#    ③ 작업자마다 x가 x1~x2, y가 y1~y2 사이면 구역 안
#       안: "⚠️ 이름 (x, y) 위험구역 안" / 밖: "   이름 (x, y) 구역 밖"
#    ④ 마지막에 "구역 안 ○명: [이름들]" (이름은 가나다순)
# ■ 출력 예 (마지막 줄)  구역 안 2명: ['김안전', '박관리']
# ■ 제출  safety_note/day05/zone_roster.py 저장 → commit·push
#
# [힌트] 막히면 하나씩 보세요
#   • 꼭짓점 풀기 → x1, y1 = zone[0]
#   • for에서 세 값을 한 번에 → for name, x, y in positions:
#   • 범위 검사 → x1 <= x <= x2 and y1 <= y <= y2
#   • 구역 안 사람은 빈 리스트 inside에 append
#   • 가나다순은 sorted(inside), 인원은 len(inside)

# 저장 위치: safety_note/day05/zone_roster.py
zone = ((100, 100), (300, 100), (300, 250), (100, 250))
positions = [("김안전", 180, 200), ("이작업", 350, 120), ("박관리", 120, 240)]
positions.append(("정안전", 250, 90))
print(positions)

x1, y1 = zone[0]
x2, y2 = zone[2]

inside = []
for name, x, y in positions:
    if x1 <= x <= x2 and y1 <= y <= y2:
        print(f"{name} ({x}, {y}) 위험구역 안")
        inside.append(name)
    else:
        print(f"{name} ({x}, {y}) 구역 밖")
print(f"구역 안 {len(inside)}명: {sorted(inside)}")
