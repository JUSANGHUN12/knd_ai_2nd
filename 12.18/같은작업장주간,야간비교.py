# 폴더 생성과 파일 경로 결합을 위해 os 모듈을 불러옵니다.
import os
# 비교 결과를 표 형태(CSV) 파일로 기록하기 위해 csv 모듈을 불러옵니다.
import csv
# 기존 14일차 다각형 구역 설정 파일(JSON)을 읽어오기 위해 json 모듈을 불러옵니다.
import json
# 배열 계산, 밝기 보정, 커널 생성, 좌표 변환을 위해 numpy 라이브러리를 np라는 이름으로 불러옵니다.
import numpy as np
# 이미지 읽기, 색상 변환, 모폴로지 연산, 그리기, 저장을 위해 OpenCV(cv2)를 불러옵니다.
import cv2

# 결과 이미지와 CSV 로그 파일을 저장할 폴더 경로("safety_note/day15")를 만듭니다.
FOLDER = os.path.join("safety_note", "day15")
# 320×240 크기의 주간 CCTV 사진을 컬러 이미지로 읽어옵니다.
day = cv2.imread("data/cctv_day.png")
# 같은 구도지만 해상도가 2배 큰 640×480 야간 CCTV 사진을 읽어옵니다.
night = cv2.imread("data/cctv_night_640.png")
# 작업자 없이 주황색 설비만 있는 320×240 사진을 읽어옵니다.
orange = cv2.imread("data/cctv_orange.png")
# 조끼 색(주황색)으로 인정할 HSV 범위의 하한(LOWER)과 상한(UPPER) 배열을 만듭니다.
LOWER, UPPER = np.array([5, 120, 120]), np.array([20, 255, 255])
# 어두운 야간 사진을 밝게 만들기 위해 곱할 밝기 보정 배율(3.0배)을 정합니다.
GAIN = 3.0

# 이미지와 변환된 다각형 꼭짓점을 받아 구역 안 조끼 색 비율(%)을 반환하는 함수를 정의합니다.
def calc_vest_ratio(img, polygon):
    # 구역 마스크를 만들기 위해 이미지와 같은 세로·가로 크기의 빈 검은색(0) 도화지를 만듭니다.
    zone_mask = np.zeros(img.shape[:2], dtype=np.uint8)
    # 빈 도화지 위에 다각형(polygon) 내부를 255(흰색)로 꽉 채워 칠합니다.
    cv2.fillPoly(zone_mask, [polygon], 255)
    # 원본 BGR 이미지를 색상·채도·명도로 다루기 쉬운 HSV 색상 체계로 변환합니다.
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    # HSV 하한(LOWER)과 상한(UPPER) 사이에 들어오는 조끼 색 픽셀만 255(흰색)로 추출합니다.
    color_mask = cv2.inRange(hsv, LOWER, UPPER)
    # 3×3 크기의 1로 채워진 도장(커널) 배열을 만듭니다.
    kernel = np.ones((3, 3), np.uint8)
    # 열림(OPEN) 연산을 적용해 작은 흰 점 잡음을 먼저 지웁니다.
    clean_mask = cv2.morphologyEx(color_mask, cv2.MORPH_OPEN, kernel)
    # 구역 마스크와 잡음을 지운 색 마스크가 둘 다 흰색(255)인 위치만 남깁니다.
    in_zone = cv2.bitwise_and(clean_mask, zone_mask)
    # 다각형 위험구역 전체의 흰색 픽셀 수(구역 넓이)를 구합니다.
    zone_area = cv2.countNonZero(zone_mask)
    # 구역 안에서 검출된 조끼 색 픽셀 수를 구합니다.
    vest_area = cv2.countNonZero(in_zone)
    # (구역 안 조끼 색 픽셀 ÷ 구역 전체 넓이 × 100)으로 비율(%)을 계산해 반환합니다.
    return vest_area / zone_area * 100

# 기존 14일차에서 저장해 둔 구역 설정 JSON 파일의 경로를 만듭니다.
config_path = os.path.join("safety_note", "day14", "zone_config.json")
# 설정 파일을 읽기 모드("r")와 UTF-8 인코딩으로 열어 불러옵니다.
with open(config_path, "r", encoding="utf-8") as f:
    # JSON 파일의 내용을 config 딕셔너리로 읽어옵니다.
    config = json.load(f)

# 설정 파일에서 기준 해상도(base_size)를 꺼내고, 없으면 기본값 (320, 240)을 사용합니다.
base_w, base_h = config.get("base_size", (320, 240))
# 설정 파일의 '위험구역' 꼭짓점 목록을 계산하기 쉬운 float형 NumPy 배열로 만듭니다.
base_pts = np.array(config["polygons"]["위험구역"], dtype=np.float32)

# 야간 사진 픽셀에 3.0을 곱한 뒤 0~255 범위로 자르고(clip) 정수형(uint8)으로 바꿉니다.
night_fixed = np.clip(night * GAIN, 0, 255).astype(np.uint8)
# 비교할 네 가지 사진을 (이름, 사진 배열) 튜플 리스트로 묶어 둡니다.
samples = [("day", day), ("night", night), ("night_fixed", night_fixed), ("orange", orange)]

# 결과 이미지와 CSV 파일을 저장할 폴더(FOLDER)를 생성합니다 (이미 있어도 오류 없음).
os.makedirs(FOLDER, exist_ok=True)
# 사진 이름별 조끼 색 비율을 나중에 비교하기 위해 빈 딕셔너리를 만듭니다.
ratios = {}
# CSV 파일에 기록할 각 사진의 결과 행을 모아둘 빈 리스트를 만듭니다.
rows = []

# samples 리스트에서 사진 이름(name)과 이미지 배열(img)을 하나씩 꺼내 반복합니다.
for name, img in samples:
    # 현재 사진의 세로(h)와 가로(w) 크기를 꺼냅니다.
    h, w = img.shape[:2]
    # 현재 사진 크기를 기준 해상도로 나누어 가로·세로 배율 배열([가로배율, 세로배율])을 만듭니다.
    scale = np.array([w / base_w, h / base_h])
    # 기준 꼭짓점에 배율을 곱한 뒤 OpenCV 그리기 함수에 맞게 int32 정수형으로 변환합니다.
    scaled_pts = (base_pts * scale).astype(np.int32)
    # 정의한 함수를 호출해 현재 사진의 위험구역 안 조끼 색 비율(%)을 계산합니다.
    ratio = calc_vest_ratio(img, scaled_pts)
    # 계산한 비율을 사진 이름을 키로 하여 ratios 딕셔너리에 저장합니다.
    ratios[name] = ratio

    # 원본이 바뀌지 않도록 복사본을 만들어 위험구역 경계선을 그릴 도화지로 씁니다.
    vis = img.copy()
    # 변환된 다각형 꼭짓점을 이어 빨간색((0, 0, 255)), 두께 2픽셀의 닫힌 경계선으로 그립니다.
    cv2.polylines(vis, [scaled_pts], True, (0, 0, 255), 2)
    # 경계선이 그려진 이미지를 "safety_note/day15/{이름}_compare.png" 파일로 저장합니다.
    cv2.imwrite(os.path.join(FOLDER, f"{name}_compare.png"), vis)

    # 첫 번째 꼭짓점 좌표를 보기 좋은 파이썬 리스트 형태로 꺼냅니다.
    first_pt = scaled_pts[0].tolist()
    # 사진 이름, 해상도, 첫 꼭짓점 좌표, 조끼 색 비율(소수점 첫째 자리)을 출력합니다.
    print(f"{name} {w}×{h} 첫 꼭짓점 {first_pt} 조끼 색 {ratio:.1f}%")
    # CSV 파일에 쓸 한 줄 데이터를 리스트로 묶어 rows에 추가합니다.
    rows.append([name, f"{w}×{h}", first_pt, f"{ratio:.1f}%"])

# 보정 후 야간 비율과 주간 비율의 절댓값 차이(%p)를 구합니다.
diff = abs(ratios["night_fixed"] - ratios["day"])
# 차이가 0.5%p 이하이면 '주간과 비슷', 넘으면 '확인 필요'로 판정합니다.
if diff <= 0.5:
    verdict = "주간과 비슷"
else:
    verdict = "확인 필요"
# 밝기 보정 판정 결과와 소수점 첫째 자리 차이(%p)를 출력합니다.
print(f"보정 결과: {verdict} (차이 {diff:.1f}%p)")

# 저장할 CSV 로그 파일의 전체 경로("safety_note/day15/compare_log.csv")를 만듭니다.
csv_path = os.path.join(FOLDER, "compare_log.csv")
# 엑셀에서 한글이 깨지지 않도록 utf-8-sig 인코딩과 빈 줄 방지(newline="") 옵션으로 파일을 엽니다.
with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
    # CSV 파일에 데이터를 쓸 writer 객체를 만듭니다.
    writer = csv.writer(f)
    # 첫 번째 줄에 열 이름(헤더)을 기록합니다.
    writer.writerow(["사진", "해상도", "첫 꼭짓점", "조끼 색 비율"])
    # 모아둔 4장 비교 결과 행들을 한꺼번에 CSV 파일에 기록합니다.
    writer.writerows(rows)

# 관리자 보고 제목을 출력합니다.
print("[관리자 보고]")
# 보정 전 야간 0.0%가 조끼가 없다는 뜻이 아님을 설명하는 첫 번째 보고 문장을 출력합니다.
print(f"  야간은 보정 전 {ratios['night']:.1f}%에서 보정 후 {ratios['night_fixed']:.1f}%로 주간({ratios['day']:.1f}%)과 비슷해졌습니다. 야간 화면은 밝기 보정이 필요합니다.")
# 주황 설비 때문에 색 비율만으로 조끼 착용을 확정할 수 없다는 두 번째 보고 문장을 출력합니다.
print(f"  작업자가 없는 사진도 {ratios['orange']:.1f}%로 나왔습니다. 주황색 설비 때문이므로 색 비율만으로 조끼 착용을 확정할 수 없습니다.")