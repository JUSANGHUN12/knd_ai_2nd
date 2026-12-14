import numpy as np

# 주어진 데이터
names = ["김민준", "이서연", "박민수", "최지우", "정하늘"]
items = ["보호구", "작업절차", "위험인지", "비상대응"]
scores = np.array([[90, 85, 78, 88],
                   [72, 95, 80, 66],
                   [55, 70, 82, 75],
                   [88, 58, 91, 84],
                   [95, 92, 89, 97]])

# 여기에 코드를 작성하세요

# ① 전체 표 크기와 박민수의 4항목 점수 및 평균 구하기
print(f"표 크기: {scores.shape}")  # .shape 속성으로 전체 표의 (행 개수, 열 개수)인 (5, 4)를 출력합니다.
park_idx = names.index("박민수")  # names 리스트에서 "박민수"의 행 번호(2번)를 찾습니다.
park_scores = scores[park_idx]  # 2번 행 전체를 꺼내 박민수의 4항목 점수 배열을 얻습니다.
print(f"박민수: {park_scores} 평균 {park_scores.mean()}")  # 박민수의 점수와 .mean()으로 구한 평균(70.5)을 출력합니다.

# ② '보호구' 항목 전원 점수와 가장 낮은 사람 찾기
gear_idx = items.index("보호구")  # items 리스트에서 "보호구"의 열 번호(0번)를 찾습니다.
gear_scores = scores[:, gear_idx]  # 모든 행(:)의 0번 열을 세로로 꺼내 전원 보호구 점수를 얻습니다.
min_gear_idx = gear_scores.argmin()  # 보호구 점수 중 가장 낮은 점수의 위치 번호(2번)를 찾습니다.
print(f"보호구 점수: {gear_scores} → 최저 {names[min_gear_idx]}")  # 전원 점수와 최저점자 이름("박민수")을 출력합니다.

# ③ for문으로 사람별 평균을 구해 배열로 변환 후 최고/최저 평균자 찾기
avg_list = []  # 작업자별 평균 점수를 차례대로 모아둘 빈 리스트를 만듭니다.
for i in range(len(names)):  # 작업자 인원수(5명)만큼 0번부터 4번까지 반복합니다.
    avg_list.append(scores[i].mean())  # i번째 작업자의 평균 점수를 계산해 리스트 끝에 추가합니다.
avg_arr = np.array(avg_list)  # 완성된 평균 점수 리스트를 NumPy 배열로 변환합니다.
print(f"사람별 평균: {avg_arr}")  # 5명의 평균 점수가 담긴 배열을 출력합니다.
print(f"최고: {names[avg_arr.argmax()]} / 최저: {names[avg_arr.argmin()]}")  # 평균이 가장 높은 사람과 가장 낮은 사람의 이름을 출력합니다.

# ④ 60점 미만 항목이 하나라도 있는 재교육 대상자 찾기
retrain_list = []  # 재교육 대상자 이름을 모아둘 빈 리스트를 만듭니다.
for i in range(len(names)):  # 0번부터 4번 작업자까지 한 명씩 순서대로 검사합니다.
    if scores[i].min() < 60:  # 해당 작업자의 4개 점수 중 최솟값(.min())이 60점 미만인지 확인합니다.
        retrain_list.append(names[i])  # 60점 미만 항목이 있다면 그 작업자의 이름을 재교육 리스트에 추가합니다.
print(f"재교육 대상: {retrain_list}")  # 재교육 대상자 명단 리스트를 출력합니다.

# ⑤ [관리자 보고] 재교육 대상 명단과 인원을 한 줄로 출력하기
print("[관리자 보고]")  # 보고서 제목 줄을 출력합니다.
retrain_str = ", ".join(retrain_list)  # 리스트에 담긴 이름들을 쉼표와 공백(", ")으로 이어 한 문자열로 만듭니다.
print(f"  60점 미만 항목이 있는 {len(retrain_list)}명({retrain_str})을 다음 주 재교육에 배정합니다.")  # 대상 인원수와 명단을 보고 문장으로 출력합니다.