import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

# 주어진 데이터
PATH = "data/cctv_day.png"
ZONE = (130, 225, 180, 310)            # y1, y2, x1, x2 (위험구역)
THRESHOLDS = [150, 180, 200, 230, 250]

# 여기에 코드를 작성하세요

# ① cctv_day.png → 흑백 uint8, 위험구역(130~224행, 180~309열) 잘라내기
img = np.array(Image.open(PATH))  # 사진을 불러와 3차원 컬러 배열(세로, 가로, RGB)로 변환합니다.
weights = np.array([0.299, 0.587, 0.114])  # 빨강·초록·파랑 각각에 적용할 밝기 변환 가중치 배열을 만듭니다.
gray = (img * weights).sum(axis=2).astype(np.uint8)  # 가중치를 곱해 채널 축(axis=2)으로 더한 뒤 uint8 흑백 배열로 바꿉니다.

y1, y2, x1, x2 = ZONE  # ZONE 튜플에 담긴 4개의 좌표를 각각 변수에 나누어 담습니다.
roi = gray[y1:y2, x1:x2]  # 전체 흑백 화면에서 위험구역(130~224행, 180~309열)만 잘라냅니다.
print(f"화면 {gray.shape}, 위험구역 {roi.shape}")  # 전체 화면 크기 (240, 320)과 위험구역 크기 (95, 130)을 출력합니다.

# ② 기준값마다 밝은 픽셀 수 계산 및 표 모양 출력 + ③ 처음으로 200개 미만이 되는 기준값 찾기
print("   기준 |     전체 |   구역 안 |   구역 밖")  # 표의 맨 윗줄 항목 이름(머리글)을 간격에 맞춰 출력합니다.
first = None  # 구역 안 밝은 픽셀이 처음으로 200개 미만이 되는 기준값을 한 번만 저장할 변수입니다.

for t in THRESHOLDS:  # 기준값 후보(150, 180, 200, 230, 250)를 하나씩 꺼내며 반복합니다.
    total_bright = (gray >= t).sum()  # 전체 화면에서 기준값 t 이상인 밝은 픽셀 총개수를 셉니다.
    in_bright = (roi >= t).sum()      # 위험구역(roi) 안에서 기준값 t 이상인 밝은 픽셀 개수를 셉니다.
    out_bright = total_bright - in_bright  # 전체 밝은 픽셀 수에서 구역 안 개수를 빼서 구역 밖 개수를 구합니다.
    print(f"{t:>6} | {total_bright:>8} | {in_bright:>8} | {out_bright:>8}")  # 각 숫자를 오른쪽 정렬 폭에 맞춰 표의 한 줄로 출력합니다.

    if first is None and in_bright < 200:  # 아직 기록된 기준값이 없고(None), 구역 안 밝은 픽셀이 200개 미만이라면 실행합니다.
        first = t  # 조건을 만족한 첫 번째 기준값(200)을 first 변수에 저장합니다.

print(f"구역 안 200개 미만이 되는 첫 기준: {first}")  # 반복문이 끝난 뒤 찾아낸 첫 기준값(200)을 출력합니다.

# ④ 기준 200 결과 화면(밝은 곳만) 저장 → bright_200.png
bright_200 = np.where(gray >= 200, gray, 0)  # 흑백 화면에서 200 이상인 밝은 곳은 원래 밝기를 유지하고, 나머지는 0(검은색)으로 바꿉니다.
plt.imsave("bright_200.png", bright_200, cmap="gray", vmin=0, vmax=255)  # 필터링된 결과 화면을 bright_200.png 파일로 저장합니다.
print("저장: bright_200.png")  # 파일 저장이 완료되었음을 화면에 출력합니다.

# ⑤ [운영 메모] 구역 밖 밝은 픽셀의 정체와 기준값 선택 이유 한 줄 출력하기
print("[운영 메모] 구역 밖 밝은 픽셀 대부분은 창문 빛이다. 200은 안전모를 잡으면서 노란 테두리를 빼는 값이지만, 창문은 기준값만으로는 못 거른다.")  # 실험 결과를 해석한 운영 메모를 출력합니다.