import numpy as np
import cv2

# 주어진 데이터 : 박스 (x, y, 가로, 세로)
photos = {"day": cv2.imread("data/cctv_day.png"), "orange": cv2.imread("data/cctv_orange.png")}
targets = {"day": [{"label": "사람", "box": (60, 106, 22, 94)},
                   {"label": "사람", "box": (190, 148, 18, 69)},
                   {"label": "설비", "box": (235, 145, 60, 55)}],
           "orange": [{"label": "사람", "box": (60, 106, 22, 94)},
                      {"label": "설비 덮개", "box": (245, 163, 40, 28)}]}

# 여기에 코드를 작성하세요
# 주어진 데이터 : 박스 (x, y, 가로, 세로)
# 마스크와 박스를 받아 몸통 부분(세로 10~70%)의 조끼 색 비율(%)과 판정 결과를 반환하는 함수를 정의합니다.
def check_vest(mask, box):
    # 박스 튜플에서 시작 좌표(x, y)와 가로·세로 크기(w, h)를 각각 꺼냅니다.
    x, y, w, h = box
    # 박스의 맨 위(y)에서 세로 높이(h)의 10%만큼 내려온 위치를 몸통 시작점(y1)으로 계산합니다.
    y1 = y + round(h * 0.1)
    # 박스의 맨 위(y)에서 세로 높이(h)의 70%만큼 내려온 위치를 몸통 끝점(y2)으로 계산합니다.
    y2 = y + round(h * 0.7)
    # 마스크 배열에서 [세로 y1:y2, 가로 x:x+w] 범위로 몸통 부분만 잘라냅니다.
    torso = mask[y1:y2, x:x + w]
    # 잘라낸 몸통 조각에서 조끼 색(255) 픽셀 수를 전체 픽셀 수로 나누고 100을 곱해 비율(%)을 구합니다.
    ratio = cv2.countNonZero(torso) / torso.size * 100
    # 비율이 60% 이상이면 '조끼 색 있음'으로 판정합니다.
    if ratio >= 60:
        status = "조끼 색 있음"
    # 비율이 60% 미만이고 20% 이상이면 '재확인'으로 판정합니다.
    elif ratio >= 20:
        status = "재확인"
    # 비율이 20% 미만이면 '조끼 색 없음'으로 판정합니다.
    else:
        status = "조끼 색 없음"
    # 계산한 조끼 색 비율과 판정 결과를 함께 반환합니다.
    return ratio, status

# 조끼 색(주황색)으로 인정할 HSV 범위의 하한 배열을 만듭니다.
lower = np.array([5, 120, 120])
# 조끼 색(주황색)으로 인정할 HSV 범위의 상한 배열을 만듭니다.
upper = np.array([20, 255, 255])

# photos 딕셔너리에서 사진 이름(name)과 이미지 배열(img)을 하나씩 꺼내 반복합니다.
for name, img in photos.items():
    # 원본 BGR 컬러 이미지를 HSV 색상 체계로 변환합니다.
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    # 사진 한 장마다 조끼 색 마스크를 한 번만 만들어 둡니다.
    mask = cv2.inRange(hsv, lower, upper)
    # 현재 검사하는 사진의 이름(day 또는 orange)을 출력합니다.
    print(name)
    # 해당 사진에 속한 탐지 박스 딕셔너리들을 하나씩 꺼내 반복합니다.
    for item in targets[name]:
        # 딕셔너리에서 탐지된 객체의 종류(label)를 꺼냅니다.
        label = item["label"]
        # 앞서 정의한 함수를 호출해 조끼 색 비율(ratio)과 판정(status)을 받아옵니다.
        ratio, status = check_vest(mask, item["box"])
        # 사람이 아닌데 '조끼 색 있음'으로 잡힌 경우 뒤에 덧붙일 표시 문구를 빈 문자열로 초기화합니다.
        note = ""
        # 만약 종류가 '사람'이 아니고 판정이 '조끼 색 있음'이라면 오탐지 안내 문구를 설정합니다.
        if label != "사람" and status == "조끼 색 있음":
            note = " ← 색이 비슷한 물체"
        # 들여쓰기와 함께 객체 종류, 반올림한 비율(%), 판정 결과, 추가 안내 문구를 한 줄로 출력합니다.
        print(f"  {label} {ratio:.0f}% {status}{note}")

# 색상만으로 조끼 착용을 확정할 수 없는 이유를 관리자 보고 한 줄로 출력합니다.
print("[관리자 보고] 설비 덮개도 조끼와 같은 색으로 잡힙니다. 색상은 참고로만 쓰고 착용 여부는 사람이 확인해야 합니다.")