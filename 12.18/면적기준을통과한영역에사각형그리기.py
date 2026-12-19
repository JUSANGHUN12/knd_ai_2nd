# ■ 출력 예
#   전체 영역: 24
#   기준 0: 24개
#   기준 50: 2개
#   기준 200: 2개
#   기준 600: 1개
#   선택한 기준: 50
#   1번 넓이 510.0 중심 (198, 177)
#   2번 넓이 931.0 중심 (70, 145)
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import numpy as np
import cv2

# 주어진 데이터
img = cv2.imread("data/cctv_noise.png")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
mask = cv2.inRange(hsv, np.array([5, 120, 120]), np.array([20, 255, 255]))
limits = [0, 50, 200, 600]                             # 시험할 면적 기준
EXPECTED = 2                                           # 사진 속 조끼 수

# 여기에 코드를 작성하세요

# 조끼 색 마스크에서 가장 바깥쪽(RETR_EXTERNAL) 윤곽선 좌표들을 단순화(CHAIN_APPROX_SIMPLE)해 찾습니다.
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
# 찾은 전체 윤곽선 영역의 개수를 출력 형식에 맞춰 출력합니다.
print(f"  전체 영역: {len(contours)}")

# 통과한 영역 개수가 EXPECTED(2개)와 정확히 같은 면적 기준을 모아둘 빈 리스트를 만듭니다.
matched_limits = []
# 시험할 면적 기준(0, 50, 200, 600)을 하나씩 limit에 꺼내 반복합니다.
for limit in limits:
    # 리스트 컴프리헨션을 사용해 넓이가 현재 기준(limit) 이상인 윤곽선만 골라냅니다.
    passed = [c for c in contours if cv2.contourArea(c) >= limit]
    # 현재 기준을 통과한 윤곽선 개수를 출력 형식에 맞춰 출력합니다.
    print(f"  기준 {limit}: {len(passed)}개")
    # 통과한 개수가 EXPECTED(2개)와 정확히 같다면 matched_limits 리스트에 현재 기준을 추가합니다.
    if len(passed) == EXPECTED:
        matched_limits.append(limit)

# 조건을 만족한 기준들 중 가장 작은 값(min)을 최종 기준으로 선택합니다.
best_limit = min(matched_limits)
# 최종적으로 선택한 면적 기준을 출력 형식에 맞춰 출력합니다.
print(f"  선택한 기준: {best_limit}")

# 선택한 최종 기준을 통과한 윤곽선들만 리스트 컴프리헨션으로 다시 추려냅니다.
selected = [c for c in contours if cv2.contourArea(c) >= best_limit]
# 원본 이미지가 직접 수정되지 않도록 복사본(out)을 만들어 사각형과 번호를 그릴 도화지로 씁니다.
out = img.copy()

# 선택된 윤곽선을 1번부터 번호(i)를 매기며 하나씩 꺼내 반복합니다.
for i, c in enumerate(selected, start=1):
    # 현재 윤곽선(c) 내부의 면적(넓이)을 계산합니다.
    area = cv2.contourArea(c)
    # 현재 윤곽선을 감싸는 가장 작은 직사각형의 왼쪽 위 좌표(x, y)와 가로·세로(w, h)를 구합니다.
    x, y, w, h = cv2.boundingRect(c)
    # 사각형의 가로 중심 좌표(cx)를 정수 나눗셈(//)으로 계산합니다.
    cx = x + w // 2
    # 사각형의 세로 중심 좌표(cy)를 정수 나눗셈(//)으로 계산합니다.
    cy = y + h // 2
    # 복사본(out) 위에 초록색((0, 255, 0)), 두께 2픽셀로 바운딩 박스 사각형을 그립니다.
    cv2.rectangle(out, (x, y), (x + w, y + h), (0, 255, 0), 2)
    # 사각형 왼쪽 위 모서리 바로 위에 초록색으로 영역 번호(1, 2)를 적어 넣습니다.
    cv2.putText(out, str(i), (x, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
    # 번호, 넓이(소수점 첫째 자리), 중심 좌표를 출력 형식에 맞춰 출력합니다.
    print(f"  {i}번 넓이 {area:.1f} 중심 ({cx}, {cy})")

# 초록 사각형과 번호가 그려진 결과 이미지를 "vest_boxes.png" 파일로 저장합니다.
cv2.imwrite("vest_boxes.png", out)