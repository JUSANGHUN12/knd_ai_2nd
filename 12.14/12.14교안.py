
# import numpy as np # NumPy를 np라는 짧은 이름으로
# import matplotlib.pyplot as plt # 그림 그리는 도구를 plt로
# img = np.array([[ 0, 0, 0, 0, 0],
#                 [ 0, 255, 255, 255, 0],
#                 [ 0, 255, 128, 255, 0],
#                 [ 0, 255, 255, 255, 0],
#                 [ 0, 0, 0, 0, 0]], dtype=np.uint8)
# print(img)
# print("크기:", img.shape) # (세로 칸 수, 가로 칸 수)
# plt.imshow(img, cmap="gray", vmin=0, vmax=255) # 0 = 검정, 255 = 흰색으로 고정
# plt.show()

# import time
# import numpy as np

# values = list(range(1000000)) # 100만 개 (풀HD 사진 한 장의 절반쯤)

# start = time.time() # 지금 시각(초)
# doubled = [v * 2 for v in values] # 리스트 : 하나씩 반복
# t_list = time.time() - start

# arr = np.array(values)
# start = time.time()
# doubled_np = arr * 2 # NumPy : 배열 전체를 한 번에
# t_np = time.time() - start

# print(f"리스트 {t_list:.4f}초 / NumPy {t_np:.4f}초 → 약 {t_list / t_np:.0f}배")
# print(doubled[:3], doubled_np[:3])
# print([1, 2] * 2, np.array([1, 2]) * 2) # 리스트는 이어 붙이고, 배열은 곱한다

# import numpy as np

# scores = [78, 92, 65, 85]
# arr = np.array(scores)
# print(scores) # 리스트 : 쉼표가 있다
# print(arr) # 배열 : 쉼표가 없다
# print(type(arr)) # <class 'numpy.ndarray'>

# zone_week = np.array([[3, 1, 4, 2, 0], # A구역 월~금 위반 건수
#                       [2, 2, 1, 5, 3], # B구역
#                       [0, 1, 0, 1, 2]]) # C구역

# print(zone_week) # 대괄호 두 겹 = 2차원 표

# mixed = np.array([1, 2.5, 3])
# print(mixed) # [1. 2.5 3. ] 한 가지 자료형(실수)으로 통일
# print(np.array([1, "2"])) # 숫자와 문자가 섞이면 전부 문자

# import numpy as np
# zone_week = np.array([[3, 1, 4, 2, 0],
#                       [2, 2, 1, 5, 3],
#                       [0, 1, 0, 1, 2]])

# print(zone_week.shape) # (3, 5) 3행 5열 → (세로, 가로)
# print(zone_week.ndim) # 2 차원 수 = 대괄호 겹 수
# print(zone_week.size) # 15 전체 칸 수 = 3 × 5
# print(zone_week.dtype) # int64 칸에 든 값의 자료형

# line = np.array([5, 3, 8])
# print(line.shape, line.ndim) # (3,) 1 쉼표 뒤가 비면 1차원
# rows, cols = zone_week.shape # 튜플이라 두 변수로 나눠 받을 수 있다
# print("행", rows, "열", cols)