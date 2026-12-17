import numpy as np
import cv2

# 주어진 데이터 : 색은 (B, G, R)
img = cv2.imread("data/cctv_day.png")
zones = [{"name": "DANGER", "color": (0, 0, 255),
          "points": [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]},
         {"name": "PATH", "color": (0, 160, 0), "points": [[0, 103], [170, 103], [170, 205], [0, 205]]},
         {"name": "WINDOW", "color": (200, 100, 0), "points": [[230, 10], [300, 10], [300, 50], [230, 50]]}]

# 여기에 코드를 작성하세요
# 주어진 데이터 : 색은 (B, G, R)
# 원본 CCTV 이미지("data/cctv_day.png")를 읽어와 img 변수에 저장합니다.
img = cv2.imread("data/cctv_day.png")
# 구역 3곳의 영문 이름, BGR 색상, 다각형 꼭짓점 좌표를 딕셔너리 리스트로 정의합니다.
zones = [{"name": "DANGER", "color": (0, 0, 255),
          "points": [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]},
         {"name": "PATH", "color": (0, 160, 0), "points": [[0, 103], [170, 103], [170, 205], [0, 205]]},
         {"name": "WINDOW", "color": (200, 100, 0), "points": [[230, 10], [300, 10], [300, 50], [230, 50]]}]

# 원본 이미지의 세로(h=240)와 가로(w=320) 크기를 꺼냅니다.
h, w = img.shape[:2]
# 원본이 직접 수정되지 않도록 똑같은 복사본(overlay)을 만들어 색을 칠할 도화지로 씁니다.
overlay = img.copy()

# 구역 3곳을 하나씩 꺼내어 복사본(overlay) 위에 각각의 색으로 먼저 모두 채웁니다.
for z in zones:
    # 리스트로 된 꼭짓점 좌표를 OpenCV가 인식할 수 있는 int32 정수형 NumPy 배열로 바꿉니다.
    pts = np.array(z["points"], dtype=np.int32)
    # 복사본(overlay) 위에서 해당 구역 다각형 내부를 지정된 색(color)으로 꽉 채워 칠합니다.
    cv2.fillPoly(overlay, [pts], z["color"])

# 모든 구역을 칠한 복사본(overlay) 35%와 원본(img) 65%를 한 번만 섞어 반투명 안내 화면을 만듭니다.
canvas = cv2.addWeighted(overlay, 0.35, img, 0.65, 0)
# 화면 아래에 붙일 높이 60, 가로 w, 3채널(BGR)짜리 흰색(255) 범례 도화지를 만듭니다.
legend = np.full((60, w, 3), 255, dtype=np.uint8)
# 범례에 각 구역 항목을 가로로 나란히 배치하기 위해 한 칸의 가로 간격(320 // 3)을 계산합니다.
step_x = w // len(zones)

# zones 리스트를 1번부터 번호(idx)를 매기며 하나씩 꺼내 반복합니다.
for idx, z in enumerate(zones, start=1):
    # 현재 구역의 꼭짓점 목록을 int32 정수형 NumPy 배열로 변환합니다.
    polygon = np.array(z["points"], dtype=np.int32)
    # 반투명해진 화면(canvas) 위에 다각형 경계선을 닫힌 도형(True)으로 두께 2픽셀로 그립니다.
    cv2.polylines(canvas, [polygon], True, z["color"], 2)

    # 꼭짓점 좌표들의 세로 방향 평균(mean(axis=0))을 구해 번호를 찍을 중심 좌표(cx, cy)를 정수로 바꿉니다.
    cx, cy = polygon.mean(axis=0).astype(int)
    # 중심 좌표(cx, cy)에 반지름 10짜리 구역 색깔 원을 안쪽까지 꽉 채워(-1) 그립니다.
    cv2.circle(canvas, (cx, cy), 10, z["color"], -1)
    # 채워진 원 안쪽에 흰색((255, 255, 255))으로 구역 번호(1, 2, 3) 글자를 적어 넣습니다.
    cv2.putText(canvas, str(idx), (cx - 5, cy + 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

    # 구역 넓이를 재기 위해 원본과 같은 크기의 빈 2차원 검은색(0) 마스크를 만듭니다.
    mask = np.zeros((h, w), dtype=np.uint8)
    # 빈 마스크 위에 현재 구역 다각형 내부를 255(흰색)로 채웁니다.
    cv2.fillPoly(mask, [polygon], 255)
    # 마스크에서 0이 아닌(255인) 픽셀 개수를 세어 구역의 넓이를 구합니다.
    area = cv2.countNonZero(mask)
    # 구역 번호, 영문 이름, 번호 중심 위치, 넓이를 출력 형식에 맞춰 한 줄씩 출력합니다.
    print(f"{idx} {z['name']} 번호 위치 ({cx}, {cy}) 넓이 {area}")

    # 범례 영역에서 현재 구역의 색 칸과 글자가 시작할 왼쪽 x 좌표를 계산합니다.
    lx = (idx - 1) * step_x + 10
    # 범례 도화지에 구역을 나타내는 14×14 크기 색 네모 칸을 꽉 채워(-1) 그립니다.
    cv2.rectangle(legend, (lx, 23), (lx + 14, 37), z["color"], -1)
    # 색 네모 칸 오른쪽에 검은색((0, 0, 0))으로 구역 번호와 영문 이름을 적어 넣습니다.
    cv2.putText(legend, f"{idx} {z['name']}", (lx + 20, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 0, 0), 1)

# 안내 화면(canvas) 아래에 흰색 범례(legend)를 세로 방향(vstack)으로 이어 붙입니다.
result = np.vstack([canvas, legend])
# 완성된 구역 안내도 이미지를 "zone_map.png" 파일로 저장합니다.
cv2.imwrite("zone_map.png", result)
# 원본 이미지 크기와 범례가 붙은 최종 안내도 크기를 출력 형식에 맞춰 출력합니다.
print(f"안내도: {img.shape} → {result.shape}")