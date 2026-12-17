# 폴더 생성과 파일 경로 결합, 폴더 내 파일 목록 조회를 위해 os 모듈을 불러옵니다.
import os
# 분석 결과를 표 형태(CSV) 파일로 기록하기 위해 csv 모듈을 불러옵니다.
import csv
# 구역 꼭짓점 좌표를 JSON 설정 파일로 저장하고 다시 읽기 위해 json 모듈을 불러옵니다.
import json
# 배열 생성과 자료형 변환, HSV 범위 지정을 위해 numpy 라이브러리를 np라는 이름으로 불러옵니다.
import numpy as np
# 이미지 읽기, 마우스 콜백, 마스크 처리, 그리기, 저장을 위해 OpenCV(cv2)를 불러옵니다.
import cv2

# 주어진 데이터
# 결과 파일과 설정 파일을 저장할 폴더 경로("safety_note/day14")를 만듭니다.
FOLDER = os.path.join("safety_note", "day14")
# 마우스로 꼭짓점을 직접 찍을지 여부를 정합니다 (False면 아래 주어진 points 사용).
USE_MOUSE = False
# 기준 화면에서 미리 지정해 둔 위험구역 다각형의 꼭짓점 좌표 목록입니다.
points = [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]
# 분석할 주간(day)과 주황 설비(orange) 사진 파일 경로를 딕셔너리로 정의합니다.
photos = {"day": "data/cctv_day.png", "orange": "data/cctv_orange.png"}
# 조끼 색(주황색)으로 인정할 HSV 범위의 하한(LOWER)과 상한(UPPER) 배열을 만듭니다.
LOWER, UPPER = np.array([5, 120, 120]), np.array([20, 255, 255])

# 결과물을 저장할 폴더(FOLDER)를 만듭니다 (이미 폴더가 있어도 오류 없이 넘어감).
os.makedirs(FOLDER, exist_ok=True)
# JSON 설정 파일의 전체 경로("safety_note/day14/zone_config.json")를 만듭니다.
config_path = os.path.join(FOLDER, "zone_config.json")

# 마우스로 직접 꼭짓점을 찍을 수 있는 모드(USE_MOUSE가 True)일 때 실행합니다.
if USE_MOUSE:
    # 마우스 클릭으로 모은 좌표를 담을 빈 리스트를 준비합니다.
    pts = []
    # 꼭짓점을 찍을 기준 화면으로 day 사진을 읽어옵니다.
    base_img = cv2.imread(photos["day"])
    # 마우스 이벤트가 발생할 때마다 호출될 콜백 함수를 정의합니다.
    def on_mouse(event, x, y, flags, param):
        # 마우스 왼쪽 버튼을 눌렀을 때(EVENT_LBUTTONDOWN)만 좌표를 기록합니다.
        if event == cv2.EVENT_LBUTTONDOWN:
            # 클릭한 (x, y) 좌표를 pts 리스트에 추가합니다.
            pts.append([x, y])
    # "Select Zone"이라는 이름의 창을 미리 생성합니다.
    cv2.namedWindow("Select Zone")
    # 해당 창에서 마우스 클릭이 일어날 때 on_mouse 함수가 실행되도록 연결합니다.
    cv2.setMouseCallback("Select Zone", on_mouse)
    # day 사진을 창에 띄우고 키보드를 누를 때까지 기다립니다.
    cv2.imshow("Select Zone", base_img)
    # 사용자가 점 찍기를 마치고 아무 키나 누르면 대기 상태에서 빠져나옵니다.
    cv2.waitKey(0)
    # 열려 있던 OpenCV 창을 모두 닫습니다.
    cv2.destroyAllWindows()
# USE_MOUSE가 False이면 미리 주어진 points 좌표를 그대로 사용합니다.
else:
    # 주어진 기본 꼭짓점 리스트를 pts 변수에 할당합니다.
    pts = points

# 다각형을 만들려면 꼭짓점이 최소 3개 이상 필요하므로, 3개 미만이면 저장하지 않고 종료합니다.
if len(pts) < 3:
    # 꼭짓점이 부족하다는 안내 문구를 출력합니다.
    print("꼭짓점이 3개 미만이라 저장하지 않습니다.")
    # 프로그램을 여기서 바로 종료합니다.
    raise SystemExit()

# 기존에 저장된 설정 파일(zone_config.json)이 이미 있다면 먼저 읽어옵니다.
if os.path.exists(config_path):
    # 읽기 모드("r")와 UTF-8 인코딩으로 기존 JSON 파일을 엽니다.
    with open(config_path, "r", encoding="utf-8") as f:
        # 파일 내용을 딕셔너리 형태로 config 변수에 불러옵니다.
        config = json.load(f)
# 기존 설정 파일이 없다면 빈 딕셔너리로 새로 시작합니다.
else:
    # 빈 딕셔너리를 config 변수에 만듭니다.
    config = {}

# 기존 설정 내용은 유지한 채 polygons 항목만 위험구역 좌표로 추가하거나 갱신합니다.
config["polygons"] = {"위험구역": pts}
# 쓰기 모드("w")로 JSON 파일을 열어 설정 딕셔너리를 저장합니다.
with open(config_path, "w", encoding="utf-8") as f:
    # 한글이 깨지지 않도록 ensure_ascii=False와 보기 좋은 들여쓰기(indent=2)를 지정해 저장합니다.
    json.dump(config, f, ensure_ascii=False, indent=2)

# 방금 저장한 설정 파일을 다시 읽어와 정상적으로 저장된 좌표를 사용합니다.
with open(config_path, "r", encoding="utf-8") as f:
    # JSON 파일 내용을 loaded 딕셔너리로 불러옵니다.
    loaded = json.load(f)

# 불러온 설정에서 '위험구역' 꼭짓점을 꺼내 OpenCV용 int32 정수형 배열로 바꿉니다.
polygon = np.array(loaded["polygons"]["위험구역"], dtype=np.int32)
# CSV 로그 파일에 쓸 각 사진의 분석 결과를 모아둘 빈 리스트를 만듭니다.
log_rows = []

# photos 딕셔너리에서 사진 이름(name)과 파일 경로(path)를 하나씩 꺼내 반복합니다.
for name, path in photos.items():
    # 현재 사진 파일을 컬러 이미지 배열로 읽어옵니다.
    img = cv2.imread(path)
    # 원본 이미지와 같은 크기의 빈 2차원 검은색(0) 도화지를 구역 마스크로 만듭니다.
    zone_mask = np.zeros(img.shape[:2], dtype=np.uint8)
    # 빈 도화지 위에 위험구역 다각형 내부를 255(흰색)로 꽉 채워 칠합니다.
    cv2.fillPoly(zone_mask, [polygon], 255)
    # 구역 마스크에서 흰색(255) 픽셀 수를 세어 위험구역의 전체 넓이를 구합니다.
    zone_area = cv2.countNonZero(zone_mask)

    # 원본 BGR 이미지를 색상·채도·명도로 다루기 쉬운 HSV 색상 체계로 변환합니다.
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    # HSV 하한(LOWER)과 상한(UPPER) 범위에 들어오는 조끼 색 픽셀만 255로 만든 마스크를 생성합니다.
    vest_mask = cv2.inRange(hsv, LOWER, UPPER)
    # 조끼 색 마스크와 구역 마스크가 둘 다 255로 겹치는 위치(구역 안 조끼 색)만 남깁니다.
    in_zone_mask = cv2.bitwise_and(vest_mask, zone_mask)
    # 겹친 마스크에서 흰색 픽셀 개수를 세어 구역 안 조끼 색 픽셀 수를 구합니다.
    vest_count = cv2.countNonZero(in_zone_mask)
    # (구역 안 조끼 색 픽셀 수 ÷ 구역 전체 넓이 × 100)으로 구역 대비 조끼 색 비율(%)을 계산합니다.
    rate = vest_count / zone_area * 100

    # 사진 이름, 구역 이름, 조끼 색 픽셀 수, 소수점 첫째 자리 비율(%)을 출력합니다.
    print(f"{name} 위험구역 조끼 색 {vest_count}픽셀 {rate:.1f}%")
    # 나중에 CSV 파일에 기록할 한 줄 데이터를 리스트로 묶어 log_rows에 추가합니다.
    log_rows.append([name, "위험구역", vest_count, f"{rate:.1f}%"])

    # 원본 이미지가 바뀌지 않도록 복사본(overlay)을 만들어 반투명 색을 칠합니다.
    overlay = img.copy()
    # 복사본 위에서 위험구역 다각형 내부를 빨간색((0, 0, 255))으로 꽉 채웁니다.
    cv2.fillPoly(overlay, [polygon], (0, 0, 255))
    # 색칠한 복사본 35%와 원본 65%를 섞어 반투명 빨간 구역 이미지를 만듭니다.
    zone_view = cv2.addWeighted(overlay, 0.35, img, 0.65, 0)
    # 반투명해진 화면 위에 빨간색 경계선을 닫힌 도형(True), 두께 2픽셀로 그립니다.
    cv2.polylines(zone_view, [polygon], True, (0, 0, 255), 2)
    # 구역 왼쪽 위 꼭짓점을 기준으로 비율 글자를 흰색으로 적어 넣습니다.
    cv2.putText(zone_view, f"VEST COLOR {rate:.1f}%", (polygon[0][0], polygon[0][1] - 8),
                cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1)
    # 구역 표시와 비율 글자를 넣은 결과 이미지를 "{name}_zone.png"로 저장합니다.
    cv2.imwrite(os.path.join(FOLDER, f"{name}_zone.png"), zone_view)

    # 구역 안 조끼 색 마스크(in_zone_mask)를 덮어 원본에서 해당 색만 남긴 이미지를 만듭니다.
    color_only = cv2.bitwise_and(img, img, mask=in_zone_mask)
    # 구역 안 조끼 색만 남긴 결과 이미지를 "{name}_color.png"로 저장합니다.
    cv2.imwrite(os.path.join(FOLDER, f"{name}_color.png"), color_only)

# CSV 로그 파일의 전체 경로("safety_note/day14/color_log.csv")를 만듭니다.
csv_path = os.path.join(FOLDER, "color_log.csv")
# 빈 줄이 생기지 않도록 newline="" 옵션을 주고 쓰기 모드("w")로 CSV 파일을 엽니다.
with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
    # CSV 파일에 데이터를 쓸 writer 객체를 만듭니다.
    writer = csv.writer(f)
    # 첫 번째 줄에 열 이름(헤더)을 기록합니다.
    writer.writerow(["사진", "구역", "조끼색픽셀", "비율"])
    # 모아둔 사진별 분석 결과 행들을 한꺼번에 CSV 파일에 기록합니다.
    writer.writerows(log_rows)

# 폴더 안에 저장된 모든 파일 이름을 가나다/알파벳순으로 정렬해 출력합니다.
print(f"저장: {sorted(os.listdir(FOLDER))}")
# 두 사진의 비율만 보고 판단할 때 생기는 오해와 운영 기준을 한 줄 메모로 출력합니다.
print("[운영 메모] orange 사진의 구역에는 작업자가 없는데 설비 덮개 때문에 비율이 더 높다. 색 비율은 조끼 착용이나 침범의 증거가 아니라 확인할 장면을 고르는 참고값이다.")