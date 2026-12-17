# import cv2
# for name in ["day", "night"]:
#     img = cv2.imread(f"data/cctv_{name}.png")
#     hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV) # BGR → HSV (크기는 그대로)
#     bgr_vest = img[120:170, 60:80] # 작업자의 조끼 부분
#     hsv_vest = hsv[120:170, 60:80]
#     print(name)
#     print(" B G R 평균:", bgr_vest.mean(axis=(0, 1)).round())
#     print(" H S V 평균:", hsv_vest.mean(axis=(0, 1)).round())
# print("HSV 배열:", hsv.shape, hsv.dtype)


# import numpy as np
# import cv2

# img = cv2.imread("data/cctv_day.png")
# hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# lower = np.array([5, 120, 120]) # H, S, V 하한
# upper = np.array([20, 255, 255]) # H, S, V 상한
# mask = cv2.inRange(hsv, lower, upper) # 세 값이 모두 범위 안이면 255

# print(mask.shape, mask.dtype, np.unique(mask))
# print("조끼 픽셀", hsv[140, 70], "→", mask[140, 70])
# print("바닥 픽셀", hsv[220, 100], "→", mask[220, 100])
# print("노란 선", hsv[101, 100], "→", mask[101, 100])

# cv2.imshow("mask", mask)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# import numpy as np
# import cv2
# colors = np.zeros((1, 4, 3), dtype=np.uint8) # 픽셀 4개짜리 그림
# colors[0] = [[0, 0, 255], [40, 0, 230], # 빨강, 자주색이 도는 빨강
# [0, 128, 255], [255, 0, 0]] # 주황, 파랑 (B, G, R)
# hsv = cv2.cvtColor(colors, cv2.COLOR_BGR2HSV)
# print("H 값:", hsv[0, :, 0])
# low = cv2.inRange(hsv, np.array([0, 120, 120]), np.array([4, 255, 255]))
# high = cv2.inRange(hsv, np.array([170, 120, 120]), np.array([179, 255, 255]))
# red = cv2.bitwise_or(low, high) # 둘 중 하나라도 255면 255
# print("앞쪽 범위:", low[0])
# print("뒤쪽 범위:", high[0])
# print("합친 결과:", red[0])

# import numpy as np
# import cv2

# lower, upper = np.array([5, 120, 120]), np.array([20, 255, 255])
# places = {"작업자 1 조끼": (60, 120, 80, 170), # (x1, y1, x2, y2)
#         "위험구역 작업자": (190, 160, 206, 195),
#         "설비 덮개": (245, 165, 285, 185)}

# #5단계: 원본에서 찾은 색만 남긴 그림을 vest_only.png로 저장하기
# for name in ["day", "orange"]:
#     img = cv2.imread(f"data/cctv_{name}.png")
#     mask = cv2.inRange(cv2.cvtColor(img, cv2.COLOR_BGR2HSV), lower, upper)
#     print(name, "전체", cv2.countNonZero(mask))
#     for place, (x1, y1, x2, y2) in places.items():
#         rate = (mask[y1:y2, x1:x2] > 0).mean() * 100
#         print(f" {place} {rate:.0f}%")

# import numpy as np
# import cv2

# img = cv2.imread("data/cctv_day.png")
# h, w = img.shape[:2]
# points = [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]] # 꼭짓점 5개
# polygon = np.array(points, dtype=np.int32) # 정수 배열로 바꾼다

# zone = np.zeros((h, w), dtype=np.uint8) # 검은 흑백 캔버스
# cv2.fillPoly(zone, [polygon], 255) # 다각형 안을 255로 채운다

# print("배열 모양:", polygon.shape)
# print("구역 안 (250, 150):", zone[150, 250])
# print("잘린 모서리 (307, 133):", zone[133, 307])
# print("구역 넓이:", cv2.countNonZero(zone), "픽셀")

# inside = cv2.bitwise_and(img, img, mask=zone) # 구역 안만 남기기
# cv2.imwrite("zone_only.png", inside)

import cv2
img = cv2.imread("data/cctv_day.png")
view = img.copy()
text = "DANGER ZONE" # 영문으로 쓴다
font = cv2.FONT_HERSHEY_SIMPLEX
scale, thick = 0.5, 1
x, y = 180, 126 # 글자의 왼쪽 아래 위치
(tw, th), base = cv2.getTextSize(text, font, scale, thick) # 글자 크기 재기
print("글자 가로", tw, "세로", th, "아래 여백", base)
cv2.rectangle(view, (x, y - th - 4), (x + tw, y + base), (0, 0, 255), -1) # 배경 칸
cv2.putText(view, text, (x, y), font, scale, (255, 255, 255), thick)
print("글자 오른쪽 끝:", x + tw, "/ 화면 가로:", img.shape[1])
cv2.imwrite("zone_text.png", view)
18