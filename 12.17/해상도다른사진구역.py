import numpy as np
import cv2

# 주어진 데이터
BASE = (320, 240)                                      # 꼭짓점을 정한 화면 크기
points = [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]
photos = {"day320": cv2.imread("data/cctv_day.png"),
          "day640": cv2.resize(cv2.imread("data/cctv_day.png"), (640, 480)),
          "night480": cv2.resize(cv2.imread("data/cctv_night.png"), (480, 360))}


# 기준 해상도(base_size)의 꼭짓점 좌표를 현재 이미지(img)의 크기에 맞게 비율로 늘려 반환하는 함수를 정의합니다.
def scale_points(points, base_size, img):
    # 기준 화면 크기 튜플에서 가로(base_w)와 세로(base_h)를 각각 꺼냅니다.
    base_w, base_h = base_size
    # 현재 이미지의 세로(h)와 가로(w) 크기를 꺼냅니다.
    h, w = img.shape[:2]
    # 현재 화면이 기준 화면보다 가로·세로로 각각 몇 배 큰지 배율 배열([가로 배율, 세로 배율])을 만듭니다.
    scale = np.array([w / base_w, h / base_h])
    # 꼭짓점 배열에 배율을 곱한 뒤, OpenCV 그리기 함수가 인식할 수 있도록 int32 정수형으로 바꿔 반환합니다.
    return (np.array(points) * scale).astype(np.int32)

# 주어진 이미지와 다각형 좌표, 밝기(V) 하한을 받아 구역 안 조끼 색 비율(%)을 계산해 반환하는 함수를 정의합니다.
def zone_vest_ratio(img, pts, v_min):
    # 구역 마스크를 만들기 위해 현재 이미지와 똑같은 크기의 빈 2차원 검은색(0) 도화지를 만듭니다.
    zone_mask = np.zeros(img.shape[:2], dtype=np.uint8)
    # 빈 도화지 위에 변환된 다각형(pts) 내부를 255(흰색)로 꽉 채워 칠합니다.
    cv2.fillPoly(zone_mask, [pts], 255)
    # 원본 BGR 이미지를 색상·채도·명도로 다루기 쉬운 HSV 색상 체계로 변환합니다.
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    # 채도(S) 하한은 150으로 고정하고, 매개변수로 받은 밝기 하한(v_min)을 넣어 HSV 하한 배열을 만듭니다.
    lower = np.array([5, 150, v_min])
    # HSV 상한 배열(H:20, S:255, V:255)을 만듭니다.
    upper = np.array([20, 255, 255])
    # 하한과 상한 사이에 들어오는 조끼 색 픽셀만 255(흰색), 나머지는 0(검정)으로 표시한 마스크를 만듭니다.
    vest_mask = cv2.inRange(hsv, lower, upper)
    # 조끼 색 마스크와 구역 마스크가 둘 다 255로 겹치는 위치(구역 안의 조끼 색)만 남깁니다.
    in_zone = cv2.bitwise_and(vest_mask, zone_mask)
    # 구역 마스크에서 0이 아닌(255인) 픽셀 개수를 세어 현재 구역의 전체 넓이를 구합니다.
    area = cv2.countNonZero(zone_mask)
    # 겹친 마스크에서 흰색 픽셀 개수를 세어 구역 안 조끼 색 픽셀 수를 구합니다.
    vest_count = cv2.countNonZero(in_zone)
    # (구역 안 조끼 색 픽셀 수 ÷ 구역 전체 넓이 × 100)으로 구역 대비 비율(%)을 계산해 반환합니다.
    return vest_count / area * 100

# photos 딕셔너리에서 사진 이름(name)과 이미지 배열(img)을 하나씩 꺼내 반복합니다.
for name, img in photos.items():
    # 현재 사진의 세로(h)와 가로(w) 크기를 꺼냅니다.
    h, w = img.shape[:2]
    # 기준 해상도(BASE)의 꼭짓점을 현재 사진의 크기에 맞게 변환합니다.
    scaled_pts = scale_points(points, BASE, img)
    # 낮 기준 밝기 하한(V=120)일 때 구역 안 조끼 색 비율을 계산합니다.
    r120 = zone_vest_ratio(img, scaled_pts, 120)
    # 어두운 환경을 고려한 낮은 밝기 하한(V=40)일 때 구역 안 조끼 색 비율을 계산합니다.
    r40 = zone_vest_ratio(img, scaled_pts, 40)
    # 두 밝기 하한 결과의 차이(절댓값)가 1%p를 넘으면 '밝기 영향', 아니면 '차이 없음'으로 판정합니다.
    status = "밝기 영향" if abs(r120 - r40) > 1 else "차이 없음"
    # 사진 이름, 해상도, V120 비율, V40 비율, 판정 결과를 소수점 첫째 자리까지 출력합니다.
    print(f"{name} {w}×{h} V120 {r120:.1f}% / V40 {r40:.1f}% {status}")

    # 원본 이미지가 바뀌지 않도록 복사본(out)을 만들어 경계선을 그릴 준비를 합니다.
    out = img.copy()
    # 변환된 다각형 경계선을 닫힌 도형(True)으로 빨간색((0, 0, 255)), 두께 2픽셀로 그립니다.
    cv2.polylines(out, [scaled_pts], True, (0, 0, 255), 2)
    # 경계선이 그려진 결과 이미지를 "사진이름_zone.png" 파일로 저장합니다.
    cv2.imwrite(f"{name}_zone.png", out)

# 해상도가 다른 사진들을 비교할 때 픽셀 수 대신 비율로 비교하는 이유를 마지막 한 줄로 출력합니다.
print("정리: 크기가 다르면 픽셀 수도 달라지므로 구역 넓이로 나눈 비율로 비교한다.")