# ■ 문제  안전 현장 데이터 4종을 NumPy 배열로 만들고, 함수 하나로 shape·ndim·size·dtype을 한 줄씩 출력한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - np.array(리스트, dtype=...)
#   - 배열.shape / .ndim / .size / .dtype
#   - def 함수, f-string
#
# ■ 할 일
#   ① describe(arr, name) 함수 : '이름: shape=… ndim=… size=… dtype=…' 한 줄 출력
#   ② 작업자 5명 점수 [78, 92, 65, 85, 70] → 1차원 배열
#   ③ 3구역 × 월~금 위반 건수 → 2차원 배열 (데이터 참고)
#   ④ 5×5 흑백 '+' 표지 : 가운데 행·열은 255, 나머지 0, dtype은 uint8
#   ⑤ 네 배열을 describe로 출력하고, 2차원 표의 행 수·열 수를 따로 출력
#
# ■ 출력 예
#   점수: shape=(5,) ndim=1 size=5 dtype=int64
#   구역×요일: shape=(3, 5) ndim=2 size=15 dtype=int64
#   표지: shape=(5, 5) ndim=2 size=25 dtype=uint8
#   섞인 값: shape=(3,) ndim=1 size=3 dtype=float64
#   행 수: 3 열 수: 5
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import numpy as np

# 주어진 데이터
scores = [78, 92, 65, 85, 70]
zone_week = [[3, 1, 4, 2, 0],
             [2, 2, 1, 5, 3],
             [0, 1, 0, 1, 2]]
mixed = [1, 2.5, 3]

# 여기에 코드를 작성하세요

# ① 배열(arr)과 이름(name)을 받아 4대 속성을 한 줄로 출력하는 함수를 정의합니다.
def describe(arr, name):
    # f-string을 사용해 배열의 모양(shape), 차원(ndim), 전체 칸 수(size), 자료형(dtype)을 출력합니다.
    print(f"{name}: shape={arr.shape} ndim={arr.ndim} size={arr.size} dtype={arr.dtype}")

# ② 작업자 5명의 점수 리스트를 1차원 NumPy 배열로 변환합니다. (모두 정수이므로 자동으로 int64가 됩니다.)
arr_scores = np.array(scores)

# ③ 3구역 × 월~금 위반 건수 리스트를 2차원 NumPy 배열로 변환합니다.
arr_zone_week = np.array(zone_week)

#④ 5×5 크기의 흑백 '+' 모양 표지를 표현한 2차원 리스트입니다. (가운데 줄과 칸만 255, 나머지는 0)
plus_sign_list = [
    [0,   0, 255,   0,   0],  # 0번 행: 가운데(2번 열)만 흰색(255)
    [0,   0, 255,   0,   0],  # 1번 행: 가운데(2번 열)만 흰색(255)
    [255, 255, 255, 255, 255],  # 2번 행(가운데 가로줄): 모두 흰색(255)
    [0,   0, 255,   0,   0],  # 3번 행: 가운데(2번 열)만 흰색(255)
    [0,   0, 255,   0,   0]   # 4번 행: 가운데(2번 열)만 흰색(255)
]

# 흑백 이미지 밝기(0~255)를 표현하기 위해 자료형을 uint8(부호 없는 8비트 정수)로 지정해 배열로 만듭니다.
arr_sign = np.array(plus_sign_list, dtype=np.uint8)

# ⑤ 정수와 실수가 섞인 리스트를 NumPy 배열로 변환합니다. (실수 2.5에 맞춰 전체가 float64가 됩니다.)
arr_mixed = np.array(mixed)

# 만들어 둔 describe 함수를 이용해 네 가지 배열의 속성을 차례대로 한 줄씩 출력합니다.
describe(arr_scores, "점수")
describe(arr_zone_week, "구역×요일")
describe(arr_sign, "표지")
describe(arr_mixed, "섞인 값")

# 2차원 표(arr_zone_week)의 모양(shape) 튜플 (3, 5)에서 0번 값(행 수)과 1번 값(열 수)을 꺼내 출력합니다.
print(f"행 수: {arr_zone_week.shape[0]} 열 수: {arr_zone_week.shape[1]}")