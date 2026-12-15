# ■ 문제  CCTV 사진을 배열로 불러와 픽셀값을 읽고, 흑백·반전·밝은 픽셀 화면을 만들어 한 장으로 저장한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - np.array(Image.open(경로))
#   - shape, dtype, 배열[y, x], 배열[:, :, 채널]
#   - 가중치 곱 + sum(axis=2)
#   - 255 - 배열, 비교 마스크, np.where, np.hstack, plt.imsave
#
# ■ 할 일
#   ① 사진 불러오기 → shape·dtype, '가로 × 세로' 출력
#   ② 작업자 1 안전모(x=70, y=112)와 조끼(x=70, y=140) 픽셀의 R, G, B
#   ③ 빨강 채널만 꺼내 shape 확인
#   ④ 흑백 변환(가중치 0.299, 0.587, 0.114) → uint8
#   ⑤ 흑백 반전, 200 이상 밝은 픽셀만 남긴 화면, 밝은 픽셀 수와 비율
#   ⑥ 흑백·반전·밝은 픽셀 세 장을 가로로 이어 compare.png 저장
#
# ■ 출력 예
#   (240, 320, 3) uint8
#   가로 320 × 세로 240
#   안전모: [246 245 247] / 조끼: [242 119  31]
#   빨강 채널: (240, 320)
#   밝은 픽셀 3009개 (3.9%)
#   비교 화면: (240, 960)
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

# 주어진 데이터 : data/cctv_day.png (세로 240 × 가로 320 컬러 사진)
PATH = "data/cctv_day.png"

# 여기에 코드를 작성하세요

img = np.array(Image.open(PATH))
print(img.shape, img.dtype)
print(img.shape[0], "×", img.shape[1])

helmet = img[112, 70]
vest = img[140, 70]
print(f"안전모: {helmet} / 조끼: {vest}")

red = img[:, :, 0]
print(f"빨강 채널: {red.shape}")

weights = np.array([0.299, 0.587, 0.114]) # R, G, B 가중치 (3,)
gray = (img * weights).sum(axis=2) # (240,320,3) × (3,) → 채널 방향으로 합
gray = gray.astype(np.uint8)

# ⑤ 흑백 반전, 200 이상 밝은 픽셀만 남긴 화면, 밝은 픽셀 수와 비율 출력하기
inverted = 255 - gray  # 최댓값 255에서 흑백 밝기를 빼서 명암이 반전된 화면을 만듭니다.
bright_mask = gray >= 200  # 흑백 화면에서 밝기가 200 이상인 칸만 True로 표시한 불리언 마스크를 만듭니다.
bright_only = np.where(bright_mask, gray, 0)  # 밝기가 200 이상이면 원래 밝기를 남기고, 미만이면 0(검은색)으로 바꿉니다.
print(f"밝은 픽셀 {bright_mask.sum()}개 ({round(bright_mask.mean() * 100, 1)}%)")  # 200 이상 픽셀 개수(3009개)와 전체 대비 비율(3.9%)을 출력합니다.

# ⑥ 흑백·반전·밝은 픽셀 세 장을 가로로 이어 compare.png 저장하기
compare_img = np.hstack((gray, inverted, bright_only))  # 세 장의 2차원 흑백 배열을 왼쪽에서 오른쪽으로 나란히 이어 붙입니다.
print(f"비교 화면: {compare_img.shape}")  # 가로가 3배(320 × 3 = 960)로 늘어난 비교 화면의 크기 (240, 960)을 출력합니다.
plt.imsave("compare.png", compare_img, cmap="gray", vmin=0, vmax=255)  # 합쳐진 비교 화면을 흑백 기준으로 compare.png 파일에 저장합니다.