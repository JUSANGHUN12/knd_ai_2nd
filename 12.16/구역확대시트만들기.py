import numpy as np
import cv2

# 주어진 데이터
img = cv2.imread("data/cctv_day.png")
zones = {"위험구역": (180, 130, 310, 225), "통로": (0, 103, 170, 205), "창문": (230, 10, 300, 50)}
H = 160                              # 맞출 높이

# 여기에 코드를 작성하세요
sep = np.full((H, 6, 3), 255, dtype=np.uint8)
parts = []
widths_sum = 0

for idx, (name, (x1, y1, x2, y2)) in enumerate(zones.items()):
    crop = img[y1:y2, x1:x2]
    orig_h, orig_w = crop.shape[:2]
    scale = H / orig_h
    new_w = round(orig_w * scale)
    resized = cv2.resize(crop, (new_w, H))
    print(f"{name} {crop.shape} → {resized.shape}")

    if idx > 0:
        parts.append(sep)
    parts.append(resized)
    widths_sum += new_w

sheet = np.hstack(parts)
cv2.imwrite("zone_sheet.png", sheet)
print(f"시트: {sheet.shape}")

expected_w = widths_sum + 6 * (len(zones) - 1)
print(f"가로 길이 확인: {sheet.shape[1] == expected_w}")