import numpy as np

# 주어진 데이터
zones = ["A구역", "B구역", "C구역", "D구역"]
days = ["월", "화", "수", "목", "금", "토", "일"]
week = np.array([[3, 1, 4, 2, 0, 1, 0],     # A구역
                 [2, 2, 1, 5, 3, 0, 0],     # B구역
                 [0, 1, 0, 1, 2, 4, 3],     # C구역
                 [1, 0, 2, 1, 1, 0, 1]])    # D구역

# 여기에 코드를 작성하세요

# ① 전체 표 크기와 주간 전체 위반 건수 합계 구하기
print(f"표 크기: {week.shape} 주간 합계: {week.sum()}")  # .shape로 표 크기 (4, 7)을, .sum()으로 전체 합계(41)를 출력합니다.

# ② B구역 한 주 전체와 합계 구하기
b_idx = zones.index("B구역")  # zones 리스트에서 "B구역"이 몇 번째 행(1번)인지 찾습니다.
b_week = week[b_idx]  # 1번 행 전체를 통째로 꺼내 B구역의 일주일 기록을 가져옵니다.
print(f"B구역 주간: {b_week} 합 {b_week.sum()}")  # B구역의 주간 배열과 합계(13)를 출력합니다.

# ③ 수요일 전 구역 기록 꺼내기
wed_idx = days.index("수")  # days 리스트에서 "수"요일이 몇 번째 열(2번)인지 찾습니다.
print(f"수요일 전 구역: {week[:, wed_idx]}")  # 모든 행(:)의 2번 열을 세로로 꺼내 수요일 전 구역 기록을 출력합니다.

# ④ 주중(월~금) 부분 표의 크기와 합, 주말(토~일) 합 구하기
weekday_table = week[:, :5]  # 모든 행(:)에서 0~4번 열(월~금)만 잘라 주중 부분 표를 만듭니다.
weekend_table = week[:, 5:]  # 모든 행(:)에서 5번 열부터 끝까지(토~일) 잘라 주말 부분 표를 만듭니다.
print(f"주중 표 크기: {weekday_table.shape} 주중 합: {weekday_table.sum()} 주말 합: {weekend_table.sum()}")  # 주중 표 크기 (4, 5)와 주중 합(32), 주말 합(9)을 출력합니다.

# ⑤ for문으로 구역별 합계 배열을 만들고 가장 많은 구역 찾기
zone_sums_list = []  # 구역별 주간 합계를 차례대로 담아둘 빈 리스트를 만듭니다.
for i in range(len(zones)):  # 구역 개수(4개)만큼 0번부터 3번까지 반복합니다.
    zone_sums_list.append(week[i].sum())  # i번째 구역 행의 합계를 구해 리스트 끝에 추가합니다.
zone_sums = np.array(zone_sums_list)  # 완성된 리스트를 NumPy 배열([11 13 11 6])로 변환합니다.
max_zone_idx = zone_sums.argmax()  # 가장 큰 합계가 들어있는 위치 번호(1번)를 찾습니다.
max_zone_name = zones[max_zone_idx]  # 위치 번호를 zones에 넣어 최다 위반 구역 이름("B구역")을 가져옵니다.
print(f"구역별 합계: {zone_sums} → 최다 {max_zone_name}")  # 구역별 합계 배열과 최다 구역 이름을 출력합니다.

# ⑥ C구역의 주말 건수와 주중 건수 구하기
c_idx = zones.index("C구역")  # zones 리스트에서 "C구역"의 행 번호(2번)를 찾습니다.
c_weekend = week[c_idx, 5:].sum()  # 2번 행(C구역)의 5번 열부터 끝까지(토~일) 잘라 합계(7건)를 구합니다.
c_weekday = week[c_idx, :5].sum()  # 2번 행(C구역)의 0~4번 열(월~금)을 잘라 합계(4건)를 구합니다.
print(f"C구역 주말 {c_weekend}건 / 주중 {c_weekday}건")  # C구역의 주말 건수와 주중 건수를 출력합니다.

# ⑦ [관리자 보고] 최다 구역 및 C구역 주말 집중 문제 두 줄 출력하기
print("[관리자 보고]")  # 보고서 제목 줄을 출력합니다.
print(f"  이번 주 위반이 가장 많은 구역은 {max_zone_name}({zone_sums[max_zone_idx]}건)입니다.")  # 최다 구역 이름과 해당 구역의 위반 건수(13건)를 첫째 줄로 출력합니다.
print(f"  C구역은 주말에 {c_weekend}건이 몰려 주말 특근 관리가 필요합니다.")  # C구역의 주말 집중 건수(7건)와 조치 사항을 둘째 줄로 출력합니다.