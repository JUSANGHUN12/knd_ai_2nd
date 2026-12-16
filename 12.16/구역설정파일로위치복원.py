# ■ 문제  구역 좌표를 기준 해상도와 함께 JSON으로 저장하고, 크기가 다른 화면 3개에서 같은 구역을 찾아낸다
#
# ■ 출력 예
#   설정 파일 확인: True
#   (320, 240)
#     위험구역 [180, 130, 310, 225] 평균 104.9 일치
#     통로 [0, 103, 170, 205] 평균 129.4 일치
#   (640, 480)
#     위험구역 [360, 260, 620, 450] 평균 105.0 일치
#     통로 [0, 206, 340, 410] 평균 129.4 일치
#   (480, 360)
#     위험구역 [270, 195, 465, 338] 평균 105.0 일치
#     통로 [0, 154, 255, 308] 평균 129.5 일치
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import json
import cv2

# 주어진 데이터
img = cv2.imread("data/cctv_day.png")
zones = {"위험구역": [180, 130, 310, 225], "통로": [0, 103, 170, 205]}
sizes = [(320, 240), (640, 480), (480, 360)]      # (가로, 세로)

# 여기에 코드를 작성하세요

h, w = img.shape[:2]
config = {
    "camera": "cctv_day",
    "base_size": [w, h],
    "zones": zones
}

with open("zone_config.json", "w", encoding="utf-8") as f:
    json.dump(config, f, ensure_ascii=False, indent=2)

with open("zone_config.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)

print(f"  설정 파일 확인: {config == loaded}")

def scale_box(box, base_size, image):
    base_w, base_h = base_size
    cur_h, cur_w = image.shape[:2]
    sx = cur_w / base_w
    sy = cur_h / base_h
    x1, y1, x2, y2 = box
    return [round(x1 * sx), round(y1 * sy), round(x2 * sx), round(y2 * sy)]

orig_means = {}
for name, (x1, y1, x2, y2) in loaded["zones"].items():
    orig_means[name] = img[y1:y2, x1:x2].mean()

for size in sizes:
    resized = cv2.resize(img, size)
    print(f"  {size}")
    for name, box in loaded["zones"].items():
        sx1, sy1, sx2, sy2 = scale_box(box, loaded["base_size"], resized)
        cur_mean = resized[sy1:sy2, sx1:sx2].mean()
        status = "확인 필요" if abs(cur_mean - orig_means[name]) >= 2 else "일치"
        print(f"    {name} {[sx1, sy1, sx2, sy2]} 평균 {cur_mean:.1f} {status}")