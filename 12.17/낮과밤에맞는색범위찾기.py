# ■ 문제  V 하한을 바꿔 가며 낮과 밤의 조끼 검출 결과를 비교하고, 두 사진에 함께 쓸 수 있는 값을 고른다
#
# ■ 출력 예
#   day 조끼 HSV [ 13 222 242]
#   night 조끼 HSV [ 14 236  80]
#   V 120 day   조끼 1560 / 1560 조끼 밖 0
#   V 120 night 조끼    0 / 1560 조끼 밖 0
#   V  80 day   조끼 1560 / 1560 조끼 밖 0
#   V  80 night 조끼  624 / 1560 조끼 밖 4
#   V  40 day   조끼 1560 / 1560 조끼 밖 0
#   V  40 night 조끼 1560 / 1560 조끼 밖 21
#   V  20 day   조끼 1560 / 1560 조끼 밖 0
#   V  20 night 조끼 1560 / 1560 조끼 밖 21
#   통과한 V 하한: [40, 20]
#   선택: 40 - 낮과 밤의 조끼를 찾으면서 어두운 픽셀은 가장 많이 거른다
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import numpy as np
import cv2

# 주어진 데이터
photos = {"day": cv2.imread("data/cctv_day.png"), "night": cv2.imread("data/cctv_night.png")}
vests = [(60, 120, 80, 170), (190, 160, 206, 195)]     # 조끼 두 벌 (x1, y1, x2, y2)
v_list = [120, 80, 40, 20]                             # 시험할 V 하한
TOTAL = 1560                                           # 조끼 두 벌의 칸 수

# 여기에 코드를 작성하세요

# BGR 사진을 HSV로 변환해 저장할 빈 딕셔너리를 만듭니다.
hsv_photos = {}
# day와 night 사진을 하나씩 꺼내어 반복합니다.
for name, img in photos.items():
    # 원본 BGR 이미지를 HSV 색상 체계로 변환해 같은 이름으로 딕셔너리에 저장합니다.
    hsv_photos[name] = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    # 배열은 [y, x] 순서이므로 (x=70, y=140) 위치의 HSV 픽셀 값을 꺼내 출력합니다.
    print(f"  {name} 조끼 HSV {hsv_photos[name][140, 70]}")

# 낮과 밤 모두 조끼를 95% 이상 찾은 V 하한 값을 모아둘 빈 리스트를 만듭니다.
passed = []

# 시험할 V 하한 값(120, 80, 40, 20)을 하나씩 v에 꺼내어 반복합니다.
for v in v_list:
    # 현재 V 하한에서 day와 night의 검출 결과가 모두 95% 이상인지 확인할 변수를 참(True)으로 초기화합니다.
    all_ok = True
    # 주간(day)과 야간(night) HSV 이미지를 하나씩 꺼내어 반복합니다.
    for name, hsv in hsv_photos.items():
        # 현재 시험할 v를 밝기 하한으로 넣어 HSV 범위의 하한 배열을 만듭니다.
        lower = np.array([5, 120, v])
        # HSV 범위의 상한 배열을 만듭니다.
        upper = np.array([20, 255, 255])
        # 하한과 상한 사이에 들어오는 픽셀만 255(흰색), 나머지는 0(검정)으로 만든 마스크를 생성합니다.
        mask = cv2.inRange(hsv, lower, upper)
        
        # 조끼 두 벌 영역 안에서 찾은 픽셀 수를 더하기 위해 0으로 초기화합니다.
        in_vest = 0
        # 두 조끼 좌표 (x1, y1, x2, y2)를 하나씩 꺼내어 반복합니다.
        for x1, y1, x2, y2 in vests:
            # 마스크에서 해당 조끼 영역([y1:y2, x1:x2])만 잘라내고 흰색(0이 아닌) 픽셀 수를 더해 누적합니다.
            in_vest += cv2.countNonZero(mask[y1:y2, x1:x2])
            
        # 화면 전체에서 찾은 픽셀 수에서 조끼 안 픽셀 수를 빼서 조끼 밖 픽셀 수를 계산합니다.
        out_vest = cv2.countNonZero(mask) - in_vest
        # 폭 정렬(:>3, :<5, :>4)을 사용해 V 하한, 시간대, 조끼 안/밖 픽셀 수를 표처럼 깔끔하게 출력합니다.
        print(f"  V {v:>3} {name:<5} 조끼 {in_vest:>4} / {TOTAL} 조끼 밖 {out_vest}")
        
        # 만약 이번 사진에서 찾은 조끼 픽셀이 전체(TOTAL)의 95% 미만이라면 통과 실패(False)로 바꿉니다.
        if in_vest < TOTAL * 0.95:
            all_ok = False
            
    # day와 night 두 사진 모두 95% 이상 통과했다면(all_ok가 True라면) 리스트에 현재 v를 추가합니다.
    if all_ok:
        passed.append(v)
# 통과한 V 하한 후보들이 담긴 리스트를 출력합니다.
print(f"  통과한 V 하한: {passed}")
# 통과한 값 중 가장 큰 값(max)을 선택해 이유와 함께 출력합니다.
best = max(passed)
print(f"  선택: {best} - 낮과 밤의 조끼를 찾으면서 어두운 픽셀은 가장 많이 거른다")

night_mask = cv2.inRange(hsv_photos["night"], np.array([5, 120, 40]), np.array([20, 255, 255]))
for x1, y1, x2, y2 in vests:
    night_mask[y1:y2, x1:x2] = 0          # 조끼 영역은 제외
out_pixels = hsv_photos["night"][night_mask == 255]
print("조끼 밖 개수:", len(out_pixels))
print("H 범위:", out_pixels[:, 0].min(), "~", out_pixels[:, 0].max())
print("S 범위:", out_pixels[:, 1].min(), "~", out_pixels[:, 1].max())
