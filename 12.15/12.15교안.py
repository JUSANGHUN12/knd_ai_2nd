# import numpy as np
# import matplotlib.pyplot as plt
# np.random.seed(0)
# frame = np.random.randint(80, 121, size=(30, 40)).astype(np.uint8) # 바닥
# frame[10:16, 5:9] = 240 # 작업자 안전모
# frame[2:8, 28:38] = 250 # 창문 빛
# mask = frame >= 200
# print("밝은 픽셀:", mask.sum(), "개 / 비율", round(mask.mean() * 100, 1), "%")
# only = np.where(mask, frame, 0) # 밝은 곳은 그대로, 나머지는 검정
# plt.imshow(only, cmap="gray", vmin=0, vmax=255)
# plt.show()

import numpy as np
import matplotlib.pyplot as plt
img = np.zeros((4, 6, 3), dtype=np.uint8) # 검은 컬러 캔버스
img[:, 0:2] = [255, 0, 0] # 왼쪽 : 빨강 (R, G, B)
img[:, 2:4] = [0, 255, 0] # 가운데 : 초록
img[:, 4:6] = [255, 200, 0] # 오른쪽 : 노랑(안전 표지)
print(img.shape) # (4, 6, 3)
print(img[0, 5]) # [255 200 0] 한 픽셀 = 숫자 3개
red = img[:, :, 0] # 빨강 채널만 → 2차원 흑백 표
print(red.shape, red[0]) # (4, 6) [255 255 0 0 255 255]
plt.imshow(img) # 컬러는 cmap 없이
plt.show() 