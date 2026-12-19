# ■ 출력 예
#   day 2 개 [(190, 160, 16, 35), (60, 120, 20, 50)]
#   noise 2 개 [(190, 160, 16, 35), (60, 120, 20, 50)]
#   orange 2 개 [(245, 165, 40, 20), (60, 120, 20, 50)]
#   주간과 잡음 사진의 박스가 같은가: True
#   확인: orange의 (245, 165) 영역은 사람이 아니라 조끼와 색이 비슷한 설비 덮개다.
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import numpy as np
import cv2

# 주어진 데이터
photos = {"day": "data/cctv_day.png", "noise": "data/cctv_noise.png", "orange": "data/cctv_orange.png"}
LOWER, UPPER = np.array([5, 120, 120]), np.array([20, 255, 255])

# 분석할 세 가지 사진(주간, 잡음, 주황 설비)의 이름과 파일 경로를 딕셔너리로 정의합니다.
photos = {"day": "data/cctv_day.png", "noise": "data/cctv_noise.png", "orange": "data/cctv_orange.png"}
# 조끼 색(주황색)으로 인정할 HSV 범위의 하한(LOWER)과 상한(UPPER) 배열을 만듭니다.
LOWER, UPPER = np.array([5, 120, 120]), np.array([20, 255, 255])

# 이미지와 최소 넓이 기준(기본값 100)을 받아 통과한 영역들의 박스·넓이 리스트를 반환하는 함수를 정의합니다.
def find_regions(img, min_area=100):
    # 원본 BGR 이미지를 색상·채도·명도로 다루기 쉬운 HSV 색상 체계로 변환합니다.
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    # HSV 하한(LOWER)과 상한(UPPER) 사이에 들어오는 조끼 색 픽셀만 255(흰색)로 만든 마스크를 생성합니다.
    mask = cv2.inRange(hsv, LOWER, UPPER)
    # 3×3 커널로 OPEN(열림) 연산을 적용해 조끼 밖의 작은 흰 점 잡음을 먼저 지웁니다.
    opened = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    # 5×5 커널로 CLOSE(닫힘) 연산을 적용해 조끼 안의 검은 구멍을 메웁니다.
    closed = cv2.morphologyEx(opened, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    # 정리된 마스크에서 가장 바깥쪽(RETR_EXTERNAL) 윤곽선 좌표들을 단순화(CHAIN_APPROX_SIMPLE)해 찾습니다.
    contours, _ = cv2.findContours(closed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # 면적 기준을 통과한 영역의 딕셔너리를 담아둘 빈 리스트를 만듭니다.
    regions = []
    # 찾은 윤곽선을 하나씩 c에 꺼내 반복합니다.
    for c in contours:
        # 현재 윤곽선(c) 내부의 면적(넓이)을 계산합니다.
        area = cv2.contourArea(c)
        # 윤곽선의 넓이가 기준(min_area) 이상인 경우에만 결과에 추가합니다.
        if area >= min_area:
            # 현재 윤곽선을 감싸는 가장 작은 직사각형의 왼쪽 위 좌표(x, y)와 가로·세로(w, h)를 구합니다.
            box = cv2.boundingRect(c)
            # 박스 좌표와 넓이를 딕셔너리로 묶어 regions 리스트 끝에 추가합니다.
            regions.append({"box": box, "area": area})
    # 기준을 통과한 영역 딕셔너리 리스트를 반환합니다.
    return regions

# 사진 이름별로 검출된 박스 좌표 리스트를 저장해 둘 빈 딕셔너리를 만듭니다.
boxes_by_photo = {}
# photos 딕셔너리에서 사진 이름(name)과 파일 경로(path)를 하나씩 꺼내 반복합니다.
for name, path in photos.items():
    # 현재 사진 파일을 컬러 이미지 배열로 읽어옵니다.
    img = cv2.imread(path)
    # 앞서 만든 find_regions 함수를 호출해 조끼 색 영역 목록을 받아옵니다.
    regions = find_regions(img)
    # 각 영역 딕셔너리에서 박스 좌표('box')만 꺼내 담을 빈 리스트를 만듭니다.
    boxes = []
    # 검출된 영역들을 하나씩 r에 꺼내 반복합니다.
    for r in regions:
        # 영역의 박스 튜플(x, y, w, h)을 boxes 리스트에 추가합니다.
        boxes.append(r["box"])
    # 나중에 사진끼리 비교할 수 있도록 사진 이름을 키로 하여 박스 리스트를 저장합니다.
    boxes_by_photo[name] = boxes
    # 사진 이름, 검출된 영역 개수, 박스 좌표 리스트를 출력 형식에 맞춰 출력합니다.
    print(f"  {name} {len(boxes)} 개 {boxes}")

# 주간(day) 사진의 박스 리스트와 잡음(noise) 사진의 박스 리스트가 완전히 같은지 True/False로 출력합니다.
print(f"  주간과 잡음 사진의 박스가 같은가: {boxes_by_photo['day'] == boxes_by_photo['noise']}")
# 조끼가 아닌 영역이 검출된 사진과 그 이유를 한 줄로 출력합니다.
print("  확인: orange의 (245, 165) 영역은 사람이 아니라 조끼와 색이 비슷한 설비 덮개다.")