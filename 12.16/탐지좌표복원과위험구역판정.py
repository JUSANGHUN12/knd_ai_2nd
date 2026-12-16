import os
import cv2

# 주어진 데이터 : 640×480 화면에서 나온 탐지 결과 (box = x, y, w, h)
img = cv2.imread("data/cctv_day.png")                # 원본 320×240

DETECT_W = 640
danger = (180, 130, 310, 225)                         # 원본 기준 위험구역
detections = [{"label": "사람", "score": 0.93, "box": (120, 212, 44, 188)},
              {"label": "사람", "score": 0.88, "box": (380, 296, 36, 136)},
              {"label": "설비", "score": 0.81, "box": (464, 286, 132, 118)},
              {"label": "사람", "score": 0.41, "box": (280, 120, 30, 80)},
              {"label": "사람", "score": 0.77, "box": (600, 360, 80, 160)}]

# 여기에 코드를 작성하세요

h, w = img.shape[:2]
scale = DETECT_W / w
os.makedirs("evidence", exist_ok=True)
danger_count = 0

for idx, det in enumerate(detections, start=1):
    if det["label"] != "사람":
        print(f"탐지 {idx} 제외: 사람 아님 ({det['label']})")
        continue
    if det["score"] < 0.5:
        print(f"탐지 {idx} 제외: 신뢰도 낮음 ({det['score']})")
        continue
    
    bx, by, bw, bh = det["box"]
    x1 = round(bx / scale)
    y1 = round(by / scale)
    x2 = round((bx + bw) / scale)
    y2 = round((by + bh) / scale)

    x1 = max(0, min(w, x1))
    y1 = max(0, min(h, y1))
    x2 = max(0, min(w, x2))
    y2 = max(0, min(h, y2))

    crop = img[y1:y2, x1:x2]
    cv2.imwrite(os.path.join("evidence", f"person_{idx}.png"), crop)

    fx, fy = (x1 + x2) // 2, y2
    zx1, zy1, zx2, zy2 = danger
    if zx1 <= fx < zx2 and zy1 <= fy < zy2:
        status = "침범"
        danger_count += 1
    else:
        status = "정상"

    print(f"탐지 {idx}: {(x1, y1, x2, y2)} 발 {(fx, fy)} {status}")

print(f"[관리자 보고] 위험구역 안 작업자 {danger_count}명. 설비 정지 상태와 출입 승인 여부를 확인하세요.")