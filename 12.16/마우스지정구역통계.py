# ■ 문제  화면에서 위험구역을 마우스로 지정하고, 같은 구역의 주간·야간 밝기 통계를 비교한다
#
# ■ 출력 예  (숫자는 드래그한 위치에 따라 달라진다)
#   원본 좌표: [180, 130, 310, 225]
#   day: 평균 112.5 표준편차 49.6 밝은 픽셀 121
#   night: 평균 36.5 표준편차 16.5 밝은 픽셀 0
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import cv2

# 주어진 데이터
day = cv2.imread("data/cctv_day.png")
photos = {"day": "data/cctv_day.png", "night": "data/cctv_night.png"}
SCALE = 2

# 여기에 코드를 작성하세요

big = cv2.resize(day, None, fx=SCALE, fy=SCALE)
x, y, w, h = cv2.selectROI("Select Zone", big)
cv2.destroyAllWindows()

if w == 0 or h == 0:
    print("구역 선택이 취소되었습니다.")
else:
    x1 = x // SCALE
    y1 = y // SCALE
    x2 = (x + w) // SCALE
    y2 = (y + h) // SCALE
    print(f"원본 좌표: {[x1, y1, x2, y2]}")

for name, path in photos.items():
        gray = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
        roi = gray[y1:y2, x1:x2]
        
        mean_val = roi.mean()
        std_val = roi.std()
        bright_cnt = (roi >= 200).sum()
        
        print(f"  {name}: 평균 {mean_val:.1f} 표준편차 {std_val:.1f} 밝은 픽셀 {bright_cnt}")
        cv2.imwrite(f"zone_{name}.png", roi)