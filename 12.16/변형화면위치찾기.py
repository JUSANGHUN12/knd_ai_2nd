# ■ 문제  크기 변경·좌우 반전·180도 회전 후 작업자 안전모의 새 좌표를 계산하고, 다시 원본 좌표로 복원한다
#
# ■ 출력 예
#   원본: (70, 112) [247 245 246]
#   640 화면: (140, 224) [246 246 246]
#   좌우 반전: (249, 112) True
#   180도 회전: (249, 127) True
#   640 → 원본: True
#   반전 → 원본: True
#   180도 → 원본: True
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import cv2

# 주어진 데이터
img = cv2.imread("data/cctv_day.png")
x, y = 70, 112                       # 원본의 안전모 좌표

# 여기에 코드를 작성하세요

h, w = img.shape[:2]        # 원본 크기: 세로(h)=240, 가로(w)=320
orig_pixel = img[y, x]      # 원본 (70, 112) 위치의 픽셀값
print(f"원본: ({x}, {y}) {orig_pixel}")

scale = 640 / w
new_h = int(round(h * scale))
resized = cv2.resize(img, (640, new_h))     # cv2.resize는 (가로, 세로) 순서로 입력

rx, ry = round(x * scale), round(y * scale) # 새 좌표: (140, 224)
print(f"640 화면: ({rx}, {ry}) {resized[ry, rx]}")
cv2.imwrite("12.16/enlarged_640.png", resized)  # 확대한 화면 저장

flipped = cv2.flip(img, 1)                  # 1은 좌우 반전
fx, fy = w - 1 - x, y                       # 새 좌표: (249, 112)
is_same_flip = (flipped[fy, fx] == orig_pixel).all()
print(f"좌우 반전: ({fx}, {fy}) {is_same_flip}")
cv2.imwrite("12.16/flip_lr.png", flipped)   # 좌우 반전 화면 저장

rotated = cv2.rotate(img, cv2.ROTATE_180)
rotx, roty = w - 1 - x, h - 1 - y           # 새 좌표: (249, 127)
is_same_rot = (rotated[roty, rotx] == orig_pixel).all()
print(f"180도 회전: ({rotx}, {roty}) {is_same_rot}")
cv2.imwrite("12.16/rotate_180.png", rotated)  # 180도 회전 화면 저장

back_640 = (round(rx / scale), round(ry / scale))
back_flip = (w - 1 - fx, fy)
back_rot = (w - 1 - rotx, h - 1 - roty)

print(f"640 → 원본: {back_640 == (x, y)}")
print(f"반전 → 원본: {back_flip == (x, y)}")
print(f"180도 → 원본: {back_rot == (x, y)}")