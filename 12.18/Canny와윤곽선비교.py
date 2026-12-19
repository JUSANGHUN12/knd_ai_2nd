# ■ 출력 예
#   Canny 경계 픽셀: 3146
#   윤곽선: 3 개
#     넓이 91.0 사각형 (192, 150, 12, 10)
#     넓이 135.5 사각형 (63, 108, 14, 12)
#     넓이 2663.0 사각형 (230, 10, 70, 40)
#   정리: Canny는 경계의 모양을 보여 주고, 개수·넓이·위치는 윤곽선으로 구한다.
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import numpy as np
import cv2

# 주어진 데이터
img = cv2.imread("data/cctv_noise.png")
gray = cv2.imread("data/cctv_noise.png", cv2.IMREAD_GRAYSCALE)

# 여기에 코드를 작성하세요

# 두 이미지를 가로로 나란히 이어 붙이기 위해 numpy 라이브러리를 np라는 이름으로 불러옵니다.
import numpy as np
# 이미지 읽기, 블러링, 경계·윤곽선 검출, 그리기, 저장을 위해 OpenCV(cv2)를 불러옵니다.
import cv2

# 윤곽선을 컬러로 그려 넣기 위해 원본 사진을 컬러 이미지로 읽어옵니다.
img = cv2.imread("data/cctv_noise.png")
# Canny와 이진화를 처리하기 위해 같은 사진을 흑백(그레이스케일) 모드로 읽어옵니다.
gray = cv2.imread("data/cctv_noise.png", cv2.IMREAD_GRAYSCALE)

# 잡음(흰 점·검은 점)을 줄이고 경계를 유지하기 위해 5×5 중앙값 블러를 적용합니다.
blurred = cv2.medianBlur(gray, 5)

# 블러 처리된 흑백 사진에서 하한 100, 상한 200 기준으로 Canny 경계선 이미지를 만듭니다.
edges = cv2.Canny(blurred, 100, 200)
# Canny 결과 이미지에서 경계선으로 잡힌 흰색(0이 아닌) 픽셀 개수를 셉니다.
edge_count = cv2.countNonZero(edges)
# Canny 경계 픽셀 수를 출력 형식에 맞춰 출력합니다.
print(f"  Canny 경계 픽셀: {edge_count}")

# 블러 이미지를 임계값 200 기준으로 이진화해 200 초과만 255(흰색), 나머지는 0(검정)으로 만듭니다.
_, binary = cv2.threshold(blurred, 200, 255, cv2.THRESH_BINARY)
# 이진화 이미지에서 가장 바깥쪽(RETR_EXTERNAL) 윤곽선 좌표들을 단순화(CHAIN_APPROX_SIMPLE)해 찾습니다.
contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
# 찾은 윤곽선의 총 개수를 출력 형식에 맞춰 출력합니다.
print(f"  윤곽선: {len(contours)} 개")

# 찾은 윤곽선을 하나씩 c에 꺼내어 반복합니다.
for c in contours:
    # 현재 윤곽선(c) 내부의 면적(넓이)을 계산합니다.
    area = cv2.contourArea(c)
    # 현재 윤곽선을 감싸는 가장 작은 직사각형의 왼쪽 위 좌표(x, y)와 가로·세로(w, h)를 구합니다.
    x, y, w, h = cv2.boundingRect(c)
    # 윤곽선의 넓이(소수점 첫째 자리)와 감싸는 사각형 좌표를 들여쓰기와 함께 출력합니다.
    print(f"    넓이 {area:.1f} 사각형 ({x}, {y}, {w}, {h})")

# 1채널(흑백)인 Canny 결과 이미지를 컬러 이미지와 이어 붙일 수 있도록 3채널(BGR)로 변환합니다.
canny_bgr = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
# 원본 컬러 사진이 직접 수정되지 않도록 복사본을 만들어 윤곽선을 그릴 도화지로 씁니다.
contour_img = img.copy()
# 복사본 위에 찾은 모든 윤곽선(-1)을 초록색((0, 255, 0)), 두께 2픽셀로 그립니다.
cv2.drawContours(contour_img, contours, -1, (0, 255, 0), 2)
# 왼쪽은 Canny 결과, 오른쪽은 윤곽선 결과를 가로 방향(hstack)으로 나란히 이어 붙입니다.
combined = np.hstack([canny_bgr, contour_img])
# 나란히 붙인 비교 이미지를 "canny_vs_contour.png" 파일로 저장합니다.
cv2.imwrite("canny_vs_contour.png", combined)

# 물체의 개수와 위치를 알기 위해 Canny와 윤곽선 중 무엇을 써야 하는지 한 줄로 정리해 출력합니다.
print("  정리: Canny는 경계의 모양을 보여 주고, 개수·넓이·위치는 윤곽선으로 구한다.")