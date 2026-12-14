# ■ 문제  AI 탐지 신뢰도와 픽셀값의 자료형을 바꿔 보고, uint8이 255를 넘으면 어떻게 되는지 확인한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - np.array(..., dtype=np.uint8)
#   - 배열.astype(np.int64 / np.float64)
#   - 배열 * 숫자, 배열 + 숫자
#   - for문, f-string
#
# ■ 할 일
#   ① 신뢰도 [0.92, 0.78, 0.65, 0.41] → 100을 곱해 정수 퍼센트 배열로 (dtype 출력)
#   ② 퍼센트 배열을 다시 실수로 바꿔 100으로 나눈 값 출력
#   ③ 픽셀 [0, 100, 200, 250] 을 uint8로 만들고 dtype 출력
#   ④ 픽셀에 10을 더한 결과와 int64로 바꾼 뒤 10을 더한 결과를 나란히 출력
#   ⑤ 결과가 달라진 칸 번호를 for문으로 찾아 출력
#
# ■ 출력 예
#   퍼센트: [92 78 65 41] int64
#   다시 실수: [0.92 0.78 0.65 0.41]
#   픽셀: [  0 100 200 250] uint8
#   uint8 + 10: [ 10 110 210   4]
#   int64 + 10: [ 10 110 210 260]
#   3번 칸 : 250 + 10 → uint8 4 / int64 260
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

# import numpy as np

# # 주어진 데이터
# conf = [0.92, 0.78, 0.65, 0.41]
# pixels = [0, 100, 200, 250]

# # ① 신뢰도 리스트를 NumPy 배열로 만든 뒤 100을 곱하고, .astype(np.int64)로 소수점을 버린 정수 퍼센트 배열로 바꿉니다.
# pct = (np.array(conf) * 100).astype(np.int64)
# # 변환된 정수 퍼센트 배열과 그 자료형(dtype)을 f-string으로 출력합니다.
# print(f"퍼센트: {pct} {pct.dtype}")

# # ② 정수 퍼센트 배열을 .astype(np.float64)로 다시 실수로 바꾼 뒤, 100으로 나누어 원래 소수점으로 되돌립니다.
# restored = pct.astype(np.float64) / 100
# # 다시 실수로 돌아온 배열을 출력합니다.
# print(f"다시 실수: {restored}")

# # ③ 픽셀 리스트를 0~255까지만 담을 수 있는 8비트 부호 없는 정수(uint8) 배열로 만듭니다.
# arr_u8 = np.array(pixels, dtype=np.uint8)
# # 만들어진 uint8 픽셀 배열과 자료형(dtype)을 출력합니다.
# print(f"픽셀: {arr_u8} {arr_u8.dtype}")

# # ④-1 uint8 자료형을 유지한 채로 10을 더합니다. (250 + 10 = 260이 되어 최댓값 255를 넘기므로 한 바퀴 돌아 4가 됩니다!)
# plus_u8 = arr_u8 + np.uint8(10)
# # ④-2 먼저 넉넉한 크기의 int64 정수 자료형으로 바꾼 뒤 10을 더합니다. (250 + 10 = 260이 정상 계산됩니다.)
# plus_i64 = arr_u8.astype(np.int64) + 10

# # 두 가지 방식으로 10을 더한 결과를 나란히 출력해 차이를 확인합니다.
# print(f"uint8 + 10: {plus_u8}")
# print(f"int64 + 10: {plus_i64}")

# # ⑤ 배열의 칸 번호(0번부터 3번까지)를 for문으로 하나씩 확인합니다.
# for i in range(len(arr_u8)):
#     # 만약 uint8로 더한 값과 int64로 더한 값이 서로 다르다면(오버플로우가 발생했다면)
#     if plus_u8[i] != plus_i64[i]:
#         # 해당 칸 번호, 원래 픽셀 값, 그리고 두 계산 결과의 차이를 출력 형식에 맞춰 출력합니다.
#         print(f"{i}번 칸 : {arr_u8[i]} + 10 → uint8 {plus_u8[i]} / int64 {plus_i64[i]}")

# import numpy as np
# import matplotlib.pyplot as plt

# steps = np.arange(0, 256, 16).reshape(4, 4).astype(np.uint8)
# print(steps) # 밝기 16단계 계단

# plt.imshow(steps, cmap="gray", vmin=0, vmax=255) # 화면에 보여 주기
# plt.title("steps") # 그림 제목
# plt.show()

# plt.imsave("steps.png", steps, cmap="gray", vmin=0, vmax=255) # PNG 파일로 저장
# print("저장 완료: steps.png")