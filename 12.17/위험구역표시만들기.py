# 슬라이드 23. 실습 - 위험구역 표시 화면 만들기 (학생용)
#
# ■ 문제  위험구역을 반투명 빨강으로 칠하고 경계선과 이름을 넣어 관제 화면용 이미지로 저장한다
#
# ■ 출력 예
#   원본 유지: True
#   구역 안 (225, 180): [ 96 145 150] → [ 67 102 182]
#   구역 밖 (100, 50): [164 164 168] → [164 164 168]
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import numpy as np
import cv2

# 주어진 데이터
img = cv2.imread("data/cctv_day.png")
points = [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]
RED = (0, 0, 255)                    # B, G, R

# 여기에 코드를 작성하세요

# 다각형 꼭짓점 좌표를 정수형 배열로 변환하기 위해 numpy 라이브러리를 np라는 이름으로 불러옵니다.
import numpy as np
# 이미지 읽기, 그리기, 합성, 저장 기능을 사용하기 위해 OpenCV(cv2) 라이브러리를 불러옵니다.
import cv2

# 원본 CCTV 이미지("data/cctv_day.png")를 읽어와 img 변수에 저장합니다.
img = cv2.imread("data/cctv_day.png")
# 위험구역을 이루는 다각형의 꼭짓점 좌표([x, y]) 목록을 리스트로 정의합니다.
points = [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]
# OpenCV는 BGR 순서이므로 빨간색을 (0, 0, 255) 튜플로 정의합니다.
RED = (0, 0, 255)

# 원본 이미지 위에 반투명 구역, 경계선, 이름표를 그려 새 이미지로 반환하는 함수를 정의합니다.
def draw_zone(img, points, label, color):
    # 원본(img)이 직접 수정되지 않도록 똑같은 복사본(overlay)을 만들어 색칠할 도화지로 씁니다.
    overlay = img.copy()
    # 파이썬 리스트로 된 꼭짓점 좌표를 OpenCV가 인식할 수 있는 int32 정수형 NumPy 배열로 바꿉니다.
    pts = np.array(points, dtype=np.int32)
    # 복사본(overlay) 위에서 다각형 내부를 지정한 색(color, 빨간색)으로 꽉 채워 칠합니다.
    cv2.fillPoly(overlay, [pts], color)
    # 색칠된 복사본(overlay) 30%와 원본(img) 70%를 섞어 구역 안이 반투명하게 보이는 새 이미지(out)를 만듭니다.
    out = cv2.addWeighted(overlay, 0.3, img, 0.7, 0)
    # 반투명해진 이미지(out) 위에 다각형 경계선을 닫힌 도형(True)으로 두께 2픽셀로 그립니다.
    cv2.polylines(out, [pts], True, color, 2)

    # 사용할 글꼴 종류(font), 글자 크기(scale), 글자 두께(thickness)를 변수로 정해둡니다.
    font, scale, thickness = cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1
    # 글자를 넣을 때 필요한 가로 길이(tw), 세로 높이(th)를 미리 계산합니다.
    (tw, th), _ = cv2.getTextSize(label, font, scale, thickness)
    # 이름표를 붙일 기준점으로 다각형의 첫 번째(왼쪽 위) 꼭짓점 좌표를 꺼냅니다.
    x, y = points[0]
    # 글자 뒤에 들어갈 배경 네모 칸을 꼭짓점 위쪽에 여백을 조금 주어 지정한 색으로 꽉 채워(-1) 그립니다.
    cv2.rectangle(out, (x, y - th - 8), (x + tw + 8, y), color, -1)
    # 배경 네모 칸 안쪽에 흰색((255, 255, 255))으로 구역 이름(label) 글자를 적어 넣습니다.
    cv2.putText(out, label, (x + 4, y - 4), font, scale, (255, 255, 255), thickness)
    # 모든 그리기가 완료된 결과 이미지(out)를 반환합니다.
    return out

# 함수를 실행하기 전에, 나중에 원본이 변하지 않았는지 비교할 원본 복사본(before)을 따로 저장해 둡니다.
before = img.copy()
# 만든 함수를 호출해 반투명 빨간색 위험구역과 "DANGER" 이름표가 그려진 결과 이미지(result)를 받습니다.
result = draw_zone(img, points, "DANGER", RED)

# 함수 실행 전 복사본(before)과 현재 원본(img)의 모든 픽셀이 똑같은지 비교해 출력합니다.
print(f"원본 유지: {(img == before).all()}")
# 구역 안 좌표(x=225, y=180)의 픽셀을 [y, x] 순서로 읽어 원본과 결과의 색 변화를 출력합니다.
print(f"구역 안 (225, 180): {img[180, 225]} → {result[180, 225]}")
# 구역 밖 좌표(x=100, y=50)의 픽셀을 읽어 색이 변하지 않고 그대로인지 출력합니다.
print(f"구역 밖 (100, 50): {img[50, 100]} → {result[50, 100]}")

# 완성된 관제 화면용 이미지를 "zone_view.png" 파일로 저장합니다.
cv2.imwrite("zone_view.png", result)