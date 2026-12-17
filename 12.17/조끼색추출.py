# ■ 문제  주간 사진에서 조끼와 비슷한 색을 마스크로 추출하고, 조끼 영역이 얼마나 잡혔는지 확인한다
# ■ 출력 예
#   조끼 H 13 S 222 V 242
#   전체 1560픽셀 (2.03%)
#   조끼 영역 100%
#   바닥 영역 0%
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import numpy as np
import cv2

# 주어진 데이터
img = cv2.imread("data/cctv_day.png")
vest_box = (60, 120, 80, 170)        # 작업자 1 조끼 (x1, y1, x2, y2)
floor_box = (20, 215, 150, 235)      # 바닥

# 여기에 코드를 작성하세요

#1단계: 조끼 픽셀 (x=70, y=140)의 H, S, V 값 출력하기
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
h_val, s_val, v_val = hsv[140, 70]
print(f"조끼 H {h_val} S {s_val} V {v_val}")

#2단계: 하한 [5, 120, 120], 상한 [20, 255, 255]로 색 마스크 만들기
lower = np.array([5, 120, 120])
upper = np.array([20, 255, 255])
mask = cv2.inRange(hsv, lower, upper)

#3단계: 전체 화면에서 찾은 픽셀 수와 비율(%) 출력하기
total_count = cv2.countNonZero(mask)
total_ratio = total_count / mask.size * 100
print(f"전체 {total_count}픽셀 ({total_ratio:.2f}%)")

#4단계: 조끼 영역과 바닥 영역에서 잡힌 비율 각각 출력하기
vx1, vy1, vx2, vy2 = vest_box
vest_roi = mask[vy1:vy2, vx1:vx2]
vest_ratio = cv2.countNonZero(vest_roi) / vest_roi.size * 100
print(f"조끼 영역 {vest_ratio:.0f}%")

#5단계: 원본에서 찾은 색만 남긴 그림을 vest_only.png로 저장하기
fx1, fy1, fx2, fy2 = floor_box
floor_roi = mask[fy1:fy2, fx1:fx2]
floor_ratio = cv2.countNonZero(floor_roi) / floor_roi.size * 100
print(f"바닥 영역 {floor_ratio:.0f}%")

only = cv2.bitwise_and(img, img, mask=mask)
cv2.imwrite("vest_only.png", only)