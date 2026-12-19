# ■ 출력 예
#   원래 마스크: (1504, 88)
#   OPEN 3: (1498, 0)
#   OPEN 9: (567, 0)
#   OPEN 17: (0, 0)
#   CLOSE 5만: (1560, 88)
#   OPEN 3 → CLOSE 5: (1560, 0)
#   정리: 커널이 크면 구멍 난 조끼부터 깎이고, 조끼 폭(16칸)을 넘으면 모두 사라진다.
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import numpy as np
import cv2

# 주어진 데이터
img = cv2.imread("data/cctv_noise.png")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
mask = cv2.inRange(hsv, np.array([5, 120, 120]), np.array([20, 255, 255]))
vests = [(60, 120, 80, 170), (190, 160, 206, 195)]     # 조끼 두 벌 (x1, y1, x2, y2)

# 여기에 코드를 작성하세요

# 마스크(m)를 받아 조끼 안에서 찾은 픽셀 수와 조끼 밖에서 잡힌 픽셀 수를 튜플로 반환하는 함수를 정의합니다.
def score(m):
    # 조끼 두 벌 영역 안의 흰색 픽셀 수를 더하기 위해 0으로 초기화합니다.
    in_vest = 0
    # 두 조끼의 좌표 (x1, y1, x2, y2)를 하나씩 꺼내 반복합니다.
    for x1, y1, x2, y2 in vests:
        # 배열은 [세로(y), 가로(x)] 순서이므로 조끼 영역만 잘라 흰색(0이 아닌) 픽셀 수를 더해 누적합니다.
        in_vest += cv2.countNonZero(m[y1:y2, x1:x2])
    # 전체 마스크의 흰색 픽셀 수에서 조끼 안 픽셀 수를 빼서 조끼 밖 픽셀 수(잡음)를 구합니다.
    out_vest = cv2.countNonZero(m) - in_vest
    # (조끼 안 픽셀 수, 조끼 밖 픽셀 수) 튜플을 반환합니다.
    return (in_vest, out_vest)

# 아무 모폴로지 연산도 하지 않은 원래 마스크의 점수를 출력합니다.
print(f"  원래 마스크: {score(mask)}")

# 시험해 볼 OPEN 커널 크기 3, 9, 17을 하나씩 k에 꺼내 반복합니다.
for k in [3, 9, 17]:
    # 가로 k, 세로 k 크기의 1로 채워진 uint8 도장(커널) 배열을 만듭니다.
    kernel = np.ones((k, k), np.uint8)
    # 작은 흰 점을 지우는 OPEN(열림: 침식 후 팽창) 연산을 적용합니다.
    opened = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    # 현재 커널 크기의 OPEN 적용 결과를 출력 형식에 맞춰 출력합니다.
    print(f"  OPEN {k}: {score(opened)}")

# 구멍을 메우기 위해 5×5 크기의 1로 채워진 uint8 도장(커널) 배열을 만듭니다.
close_kernel = np.ones((5, 5), np.uint8)
# OPEN 없이 CLOSE(닫힘: 팽창 후 침식) 5만 적용한 마스크를 만듭니다.
closed_only = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, close_kernel)
# CLOSE 5만 적용했을 때의 조끼 안·밖 픽셀 수 결과를 출력합니다.
print(f"  CLOSE 5만: {score(closed_only)}")

# 먼저 3×3 커널로 OPEN 연산을 적용해 조끼 밖의 작은 흰 점 잡음을 지웁니다.
open_3 = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
# 점 잡음이 지워진 마스크에 5×5 커널로 CLOSE 연산을 적용해 조끼 안의 검은 구멍을 메웁니다.
clean_mask = cv2.morphologyEx(open_3, cv2.MORPH_CLOSE, close_kernel)
# OPEN 3 → CLOSE 5 순서로 적용했을 때의 조끼 안·밖 픽셀 수 결과를 출력합니다.
print(f"  OPEN 3 → CLOSE 5: {score(clean_mask)}")

# 가장 좋은 결과인 OPEN 3 → CLOSE 5 마스크를 "clean_mask.png" 파일로 저장합니다.
cv2.imwrite("clean_mask.png", clean_mask)
# 커널이 너무 클 때 생기는 문제를 한 줄로 정리해 출력합니다.
print("  정리: 커널이 크면 구멍 난 조끼부터 깎이고, 조끼 폭(16칸)을 넘으면 모두 사라진다.")