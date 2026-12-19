import numpy as np
import cv2
img = cv2.imread("data/cctv_noise.png")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
mask = cv2.inRange(hsv, np.array([5, 120, 120]), np.array([20, 255, 255])) # 14일차 조끼 색
opened = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) # 점 지우기
closed = cv2.morphologyEx(opened, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)) # 구멍 메우기
for name, m in [("원래", mask), ("OPEN", opened), ("OPEN+CLOSE", closed)]:
    vest = cv2.countNonZero(m[120:170, 60:80]) + cv2.countNonZero(m[160:195, 190:206])
    print(f"{name}: 조끼 {vest} / 1560, 조끼 밖 {cv2.countNonZero(m) - vest}")