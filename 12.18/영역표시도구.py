# 폴더 생성, 파일 경로 결합, 폴더 안 파일 목록 조회를 위해 os 모듈을 불러옵니다.
import os
# 검출 결과를 표 형태(CSV) 파일로 기록하기 위해 csv 모듈을 불러옵니다.
import csv
# 기존 14일차 다각형 구역 설정 파일(JSON)을 읽어오기 위해 json 모듈을 불러옵니다.
import json
# 배열 생성, 커널(도장) 만들기, 다각형 좌표 변환을 위해 numpy 라이브러리를 np라는 이름으로 불러옵니다.
import numpy as np
# 이미지 읽기, 색상 변환, 모폴로지 연산, 윤곽선 검출, 도형·글자 그리기, 저장을 위해 OpenCV(cv2)를 불러옵니다.
import cv2

# 주어진 데이터
# 결과 이미지와 CSV 로그 파일을 저장할 폴더 경로("safety_note/day15")를 만듭니다.
FOLDER = os.path.join("safety_note", "day15")
# 분석할 세 가지 사진(주간, 잡음, 주황 설비)의 이름과 파일 경로를 딕셔너리로 정의합니다.
photos = {"day": "data/cctv_day.png", "noise": "data/cctv_noise.png", "orange": "data/cctv_orange.png"}
# 조끼 색 범위(HSV), 모폴로지 커널 크기(open, close), 최소 넓이 기준(min_area)을 하나의 딕셔너리로 모아 둡니다.
SETTINGS = {"lower": [5, 120, 120], "upper": [20, 255, 255],
            "open": 3, "close": 5, "min_area": 100}

# 원본 이미지와 설정 딕셔너리를 받아 잡음을 정리한 조끼 색 마스크를 반환하는 함수를 정의합니다.
def clean_mask(img, settings):
    # 원본 BGR 이미지를 색상·채도·명도로 다루기 쉬운 HSV 색상 체계로 변환합니다.
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    # 설정에 들어 있는 하한·상한 리스트를 NumPy 배열로 바꿔 조끼 색 픽셀만 255(흰색)로 추출합니다.
    mask = cv2.inRange(hsv, np.array(settings["lower"]), np.array(settings["upper"]))
    # 설정에 적힌 open 크기만큼의 1로 채워진 도장(커널) 배열을 만듭니다.
    open_kernel = np.ones((settings["open"], settings["open"]), np.uint8)
    # 열림(OPEN) 연산을 적용해 조끼 밖의 작은 흰 점 잡음을 먼저 지웁니다.
    opened = cv2.morphologyEx(mask, cv2.MORPH_OPEN, open_kernel)
    # 설정에 적힌 close 크기만큼의 1로 채워진 도장(커널) 배열을 만듭니다.
    close_kernel = np.ones((settings["close"], settings["close"]), np.uint8)
    # 닫힘(CLOSE) 연산을 적용해 조끼 안의 검은 구멍을 메웁니다.
    closed = cv2.morphologyEx(opened, cv2.MORPH_CLOSE, close_kernel)
    # 잡음이 정리된 최종 조끼 색 마스크를 반환합니다.
    return closed

# 정리된 마스크, 다각형 구역 좌표, 설정 딕셔너리를 받아 구역 안 검출 영역 리스트를 반환하는 함수를 정의합니다.
def find_regions(mask, polygon, settings):
    # 구역 마스크를 만들기 위해 마스크와 같은 크기의 빈 2차원 검은색(0) 도화지를 만듭니다.
    zone_mask = np.zeros(mask.shape[:2], dtype=np.uint8)
    # 빈 도화지 위에 다각형(polygon) 내부를 255(흰색)로 꽉 채워 칠합니다.
    cv2.fillPoly(zone_mask, [polygon], 255)
    # 조끼 색 마스크와 구역 마스크가 둘 다 255로 겹치는 위치(구역 안 조끼 색)만 남깁니다.
    in_zone = cv2.bitwise_and(mask, zone_mask)
    # 겹친 마스크에서 가장 바깥쪽(RETR_EXTERNAL) 윤곽선 좌표들을 단순화(CHAIN_APPROX_SIMPLE)해 찾습니다.
    contours, _ = cv2.findContours(in_zone, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # 면적 기준을 통과한 영역의 ((x, y, w, h), 넓이) 튜플을 모아둘 빈 리스트를 만듭니다.
    regions = []
    # 찾은 윤곽선을 하나씩 c에 꺼내 반복합니다.
    for c in contours:
        # 현재 윤곽선(c) 내부의 면적(넓이)을 계산합니다.
        area = cv2.contourArea(c)
        # 넓이가 설정의 최소 기준(min_area) 이상일 때만 결과에 추가합니다.
        if area >= settings["min_area"]:
            # 현재 윤곽선을 감싸는 가장 작은 직사각형의 좌표와 크기(x, y, w, h)를 구합니다.
            box = cv2.boundingRect(c)
            # (박스 좌표, 넓이) 튜플을 regions 리스트 끝에 추가합니다.
            regions.append((box, area))
    # 기준을 통과한 영역 목록을 반환합니다.
    return regions

# 원본 이미지, 다각형 구역 좌표, 검출 영역 리스트를 받아 시각화 이미지를 반환하는 함수를 정의합니다.
def draw_result(img, polygon, regions):
    # 원본 이미지가 직접 바뀌지 않도록 복사본(out)을 만들어 도형과 글자를 그립니다.
    out = img.copy()
    # 다각형 위험구역 경계선을 닫힌 도형(True), 빨간색((0, 0, 255)), 두께 2픽셀로 그립니다.
    cv2.polylines(out, [polygon], True, (0, 0, 255), 2)
    # 검출된 영역마다 박스 좌표와 넓이를 꺼내 반복합니다.
    for (x, y, w, h), area in regions:
        # 각 검출 영역을 초록색((0, 255, 0)), 두께 2픽셀의 사각형으로 그립니다.
        cv2.rectangle(out, (x, y), (x + w, y + h), (0, 255, 0), 2)
    # 사진 왼쪽 위 모서리 부근에 검출된 영역 개수를 흰색 글자로 적어 넣습니다.
    cv2.putText(out, f"regions: {len(regions)}", (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    # 구역선, 사각형, 개수가 그려진 결과 이미지를 반환합니다.
    return out

# 기존 14일차에서 저장해 둔 구역 설정 JSON 파일의 경로를 만듭니다.
config_path = os.path.join("safety_note", "day14", "zone_config.json")
# 설정 파일을 읽기 모드("r")와 UTF-8 인코딩으로 열어 불러옵니다.
with open(config_path, "r", encoding="utf-8") as f:
    # JSON 내용을 config 딕셔너리로 읽어옵니다.
    config = json.load(f)
# 읽어온 '위험구역' 꼭짓점을 OpenCV 그리기 함수가 쓸 수 있는 int32 정수형 배열로 변환합니다.
polygon = np.array(config["polygons"]["위험구역"], dtype=np.int32)

# 결과물을 저장할 폴더(FOLDER)를 생성합니다 (이미 폴더가 있어도 오류 없이 넘어감).
os.makedirs(FOLDER, exist_ok=True)
# 기본 설정(SETTINGS)을 복사해 원본은 건드리지 않은 채 엄격한 비교용 설정 딕셔너리를 만듭니다.
strict = SETTINGS.copy()
# 복사한 설정 딕셔너리에서 최소 면적 기준(min_area)만 600으로 높입니다.
strict["min_area"] = 600

# CSV 파일에 기록할 각 검출 결과 행을 모아둘 빈 리스트를 만듭니다.
log_rows = []

# photos 딕셔너리에서 사진 이름(name)과 파일 경로(path)를 하나씩 꺼내 반복합니다.
for name, path in photos.items():
    # 현재 사진 파일을 컬러 이미지 배열로 읽어옵니다.
    img = cv2.imread(path)
    # clean_mask 함수를 호출해 잡음이 정리된 조끼 색 마스크를 만듭니다.
    mask = clean_mask(img, SETTINGS)
    # 기본 설정(min_area=100)으로 위험구역 안 조끼 색 영역을 검출합니다.
    regions = find_regions(mask, polygon, SETTINGS)
    # 엄격한 설정(min_area=600)으로 같은 마스크에서 다시 영역을 검출합니다.
    strict_regions = find_regions(mask, polygon, strict)

    # 기본 설정 결과와 엄격한 설정(600) 결과를 나란히 출력합니다.
    print(f"{name} 기준 {SETTINGS['min_area']} → {len(regions)}개 {regions} / 기준 {strict['min_area']} → {len(strict_regions)}개")

    # 검출된 영역마다 1번부터 번호(i)를 매기며 반복해 CSV 로그 행을 만듭니다.
    for i, (box, area) in enumerate(regions, start=1):
        # 사진 이름, 번호, 박스 좌표, 넓이, 사용한 설정 딕셔너리를 한 행으로 묶어 추가합니다.
        log_rows.append([name, i, box, area, str(SETTINGS)])

    # draw_result 함수를 호출해 경계선, 검출 사각형, 영역 수가 표시된 이미지를 만듭니다.
    vis = draw_result(img, polygon, regions)
    # 결과 이미지를 "safety_note/day15/{사진이름}_regions.png" 파일로 저장합니다.
    cv2.imwrite(os.path.join(FOLDER, f"{name}_regions.png"), vis)

# 저장할 CSV 로그 파일의 전체 경로("safety_note/day15/region_log.csv")를 만듭니다.
csv_path = os.path.join(FOLDER, "region_log.csv")
# 엑셀에서 한글이 깨지지 않도록 utf-8-sig 인코딩과 빈 줄 방지(newline="") 옵션으로 파일을 엽니다.
with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
    # CSV 파일에 데이터를 쓸 writer 객체를 만듭니다.
    writer = csv.writer(f)
    # 첫 번째 줄에 열 이름(헤더)을 기록합니다.
    writer.writerow(["사진", "번호", "박스", "넓이", "설정"])
    # 모아둔 검출 결과 행들을 한꺼번에 CSV 파일에 기록합니다.
    writer.writerows(log_rows)

# 폴더 안에 저장된 모든 파일 이름을 가나다/알파벳순으로 정렬해 출력합니다.
print(f"저장: {sorted(os.listdir(FOLDER))}")
# 기준을 높였을 때 생긴 문제와 설정값을 함께 남겨야 하는 이유를 운영 메모로 출력합니다.
print("[운영 메모] 기준을 600으로 높이면 작업자는 놓치고 설비 덮개만 남는다. 결과와 설정값을 함께 남겨야 왜 잡혔는지, 왜 놓쳤는지 설명할 수 있다.")