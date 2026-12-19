# 커널(도장) 배열과 HSV 색상 범위 배열을 만들기 위해 numpy 라이브러리를 np라는 이름으로 불러옵니다.
import numpy as np
# 이미지 읽기, 중앙값 블러, 색상 변환, 모폴로지 연산, 윤곽선 검출을 위해 OpenCV(cv2)를 불러옵니다.
import cv2

# 잡음이 섞인 CCTV 사진("data/cctv_noise.png")을 컬러 이미지로 읽어옵니다.
img = cv2.imread("data/cctv_noise.png")
# 작업자 두 명의 조끼 영역 (x1, y1, x2, y2) 좌표를 리스트로 정의합니다.
vests = [(60, 120, 80, 170), (190, 160, 206, 195)]
# 시험해 볼 4가지 잡음 제거 방법과 각 방법의 처리 단계를 딕셔너리로 정의합니다.
methods = {"그대로": [], "블러만": ["median"], "OPEN만": ["open"],
           "OPEN+CLOSE": ["open", "close"]}
# 조끼 색(주황색)으로 인정할 HSV 범위의 하한(LOWER)과 상한(UPPER) 배열을 만듭니다.
LOWER, UPPER = np.array([5, 120, 120]), np.array([20, 255, 255])

# 이미지와 처리 단계 리스트(steps)를 받아 잡음을 정리한 조끼 색 마스크를 반환하는 함수를 정의합니다.
def make_mask(img, steps):
    # 원본 이미지를 직접 바꾸지 않기 위해 target 변수에 먼저 할당합니다.
    target = img
    # 단계 목록에 'median'이 들어 있으면 색을 뽑기 전에 컬러 이미지에 5×5 중앙값 블러를 적용합니다.
    if "median" in steps:
        target = cv2.medianBlur(target, 5)
    # BGR 이미지를 색상·채도·명도로 다루기 쉬운 HSV 색상 체계로 변환합니다.
    hsv = cv2.cvtColor(target, cv2.COLOR_BGR2HSV)
    # HSV 하한(LOWER)과 상한(UPPER) 사이에 들어오는 조끼 색 픽셀만 255(흰색)로 만든 마스크를 생성합니다.
    mask = cv2.inRange(hsv, LOWER, UPPER)
    # 단계 목록에 'open'이 들어 있으면 3×3 커널로 작은 흰 점 잡음을 지우는 열림 연산을 적용합니다.
    if "open" in steps:
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    # 단계 목록에 'close'가 들어 있으면 5×5 커널로 내부 검은 구멍을 메우는 닫힘 연산을 적용합니다.
    if "close" in steps:
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    # 모든 지정 단계를 거친 최종 마스크를 반환합니다.
    return mask

# 통과한 방법 중 가장 단계 수가 적은 방법의 이름을 저장할 변수를 초기화합니다.
best_name = None
# 가장 적은 단계 수를 비교하기 위해 처음에는 None으로 비워 둡니다.
best_steps = None

# methods 딕셔너리에서 방법 이름(name)과 단계 리스트(steps)를 하나씩 꺼내 반복합니다.
for name, steps in methods.items():
    # 현재 방법의 단계를 적용해 조끼 색 마스크를 만듭니다.
    mask = make_mask(img, steps)
    # 마스크에서 가장 바깥쪽(RETR_EXTERNAL) 윤곽선 좌표들을 찾아 영역 개수를 구할 준비를 합니다.
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    # 찾은 전체 윤곽선(영역)의 개수를 count 변수에 저장합니다.
    count = len(contours)

    # 조끼 두 벌 영역 안에서 찾은 흰색 픽셀 수를 더하기 위해 0으로 초기화합니다.
    in_vest = 0
    # 두 조끼의 좌표 (x1, y1, x2, y2)를 하나씩 꺼내 반복합니다.
    for x1, y1, x2, y2 in vests:
        # 배열은 [세로(y), 가로(x)] 순서이므로 조끼 영역만 잘라 흰색(0이 아닌) 픽셀 수를 누적합니다.
        in_vest += cv2.countNonZero(mask[y1:y2, x1:x2])

    # (조끼 안에서 찾은 칸 ÷ 전체 조끼 넓이 1560 × 100)으로 채움 비율(%)을 계산합니다.
    fill_rate = in_vest / 1560 * 100
    # 전체 마스크의 흰색 픽셀 수에서 조끼 안 픽셀 수를 빼서 조끼 밖 픽셀 수(잡음)를 구합니다.
    out_vest = cv2.countNonZero(mask) - in_vest

    # 영역 2개, 채움 비율 99% 이상, 조끼 밖 픽셀 0을 모두 만족하면 '통과'로 판정합니다.
    if count == 2 and fill_rate >= 99 and out_vest == 0:
        # 통과 표시를 저장합니다.
        status = "통과"
        # 아직 선택된 방법이 없거나 현재 방법의 단계 수가 더 적으면 최종 선택값을 갱신합니다.
        if best_steps is None or len(steps) < best_steps:
            best_name = name
            best_steps = len(steps)
    # 세 가지 통과 조건 중 하나라도 만족하지 못하면 '-'로 표시합니다.
    else:
        status = "-"

    # 방법 이름, 영역 수, 채움 비율(소수점 첫째 자리), 조끼 밖 픽셀 수, 통과 여부를 출력합니다.
    print(f"{name}: 영역 {count}개 채움 {fill_rate:.1f}% 조끼 밖 {out_vest} {status}")

# 통과한 방법 중 가장 적은 단계로 정답과 일치한 방법의 이름을 출력합니다.
print(f"선택: {best_name}")
# 블러만 했을 때 남는 문제를 한 줄로 정리해 출력합니다.
print("정리: 블러만 하면 2×2 주황 얼룩이 일부 남고 조끼 모서리가 둥글게 깎인다.")