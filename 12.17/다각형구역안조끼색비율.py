import numpy as np
import cv2

img = cv2.imread("data/cctv_day.png")
zones = {"위험구역": [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]],
         "통로": [[0, 103], [170, 103], [170, 205], [0, 205]]}

def zone_mask(img, points):
    # 원본과 같은 가로·세로의 검은 마스크를 만든다
    mask = np.zeros(img.shape[:2], dtype=np.uint8)
    # 꼭짓점 목록을 정수 배열로 바꾼다
    polygon = np.array(points, dtype=np.int32)
    # 다각형 안쪽을 흰색(255)으로 채운다
    cv2.fillPoly(mask, [polygon], 255)
    return mask

# 색을 비교하기 쉽게 BGR 사진을 HSV로 바꾼다
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
# 조끼 주황색의 아래 경계와 위 경계
lower = np.array([5, 120, 120])
upper = np.array([20, 255, 255])
# 범위 안 픽셀만 255인 조끼 색 마스크
vest = cv2.inRange(hsv, lower, upper)

# 두 구역에 들어가지 않은 조끼 색을 계산하려고 합계를 모아 둔다
vest_inside = 0
# 구역 두 곳을 한 장에 합칠 빈 마스크
both = np.zeros(img.shape[:2], dtype=np.uint8)

for name, points in zones.items():
    # 이 구역의 다각형 마스크
    zone = zone_mask(img, points)
    # 구역 안 픽셀 수
    area = cv2.countNonZero(zone)
    # 구역 마스크와 조끼 색 마스크가 둘 다 255인 곳만 남긴다
    vest_in_zone = cv2.bitwise_and(vest, zone)
    # 그 겹친 픽셀 수
    vest_count = cv2.countNonZero(vest_in_zone)
    # 구역 넓이 중에서 조끼 색이 차지하는 비율
    ratio = vest_count / area * 100
    print(f"  {name} 넓이 {area} 조끼 색 {vest_count} ({ratio:.1f}%)")
    vest_inside = vest_inside + vest_count
    # 같은 캔버스에 이 다각형도 흰색으로 칠해 두 구역을 합친다
    cv2.fillPoly(both, [np.array(points, dtype=np.int32)], 255)

# 전체 조끼 색에서 구역 안 조끼 색을 빼면 구역 밖만 남는다
outside = cv2.countNonZero(vest) - vest_inside
print(f"  구역 밖 조끼 색: {outside}")

# 합친 마스크 부분만 원본 색을 남긴다
zones_only = cv2.bitwise_and(img, img, mask=both)
cv2.imwrite("zones_only.png", zones_only)
