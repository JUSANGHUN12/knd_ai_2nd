import cv2
img = cv2.imread("data/cctv_day.png")
SCALE = 2
big = cv2.resize(img, None, fx=SCALE, fy=SCALE) # 크게 보여 주고 고른다

x, y, bw, bh = cv2.selectROI("drag zone + Enter", big) # 드래그 → Enter
cv2.destroyAllWindows()
print("선택 (x, y, 가로, 세로):", (x, y, bw, bh))

if bw == 0 or bh == 0: # c 키 = 취소
    print("선택을 취소했습니다.")
else:
    box = [x // SCALE, y // SCALE, (x + bw) // SCALE, (y + bh) // SCALE]
    print("원본 좌표 (x1, y1, x2, y2):", box)