import cv2

img = cv2.imread("data/cctv_day.png")
points = {"안전모": (70, 112), "조끼": (70, 140), "창문": (250, 30)}
boxes = [(60, 106, 22, 94), (190, 148, 18, 69), (290, 190, 60, 70)]

for name, (x, y) in points.items():
    print(f"  {name} (x={x}, y={y}) → {img[y, x]}")

def to_xyxy(box):
    x, y, w, h = box
    return (x, y, x + w, y + h)

def crop(image, box):
    height, width = image.shape[:2]
    x1, y1, x2, y2 = to_xyxy(box)
    x1 = max(0, min(x1, width))
    y1 = max(0, min(y1, height))
    x2 = max(0, min(x2, width))
    y2 = max(0, min(y2, height))
    return image[y1:y2, x1:x2].copy()

for i, box in enumerate(boxes, start=1):
    x, y, w, h = box
    xyxy = to_xyxy(box)
    cropped = crop(img, box)
    cv2.imwrite(f"crop{i}.png", cropped)
    ch, cw = cropped.shape[:2]
    line = f"  박스 {i}: {xyxy} → {cropped.shape}"
    if cw != w or ch != h:
        line += " ← 화면 밖 잘림"
    print(line)
