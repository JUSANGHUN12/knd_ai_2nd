import cv2

# 주어진 데이터 : 지점 이름 → (x, y)
gray = cv2.imread("data/cctv_day.png", cv2.IMREAD_GRAYSCALE)
points = {"안전모": (70, 112), "설비": (260, 180), "창문": (250, 30),
          "출입문": (112, 280), "비상등": (320, 500)}

# 여기에 코드를 작성하세요

h, w = gray.shape

def inside(x, y, w, h):
    return 0 <= x < w and 0 <= y < h

ok_count = 0
fix_list = []

for name, (x, y) in points.items():
    if inside(x, y, w, h):
        ok_count += 1
        val = gray[y, x]
        if val >= 200:
            label = "밝음"
        elif val < 80:
            label = "어두움"
        else:
            label = "보통"
        print(f"{name} ({x}, {y}) 밝기 {val} {label}")
    else:
        fix_list.append(name)
        if inside(y, x, w, h):
            print(f"{name} ({x}, {y}) 가로·세로 뒤바뀜 의심 → ({y}, {x})")
        else:
            print(f"{name} ({x}, {y}) 화면 밖")

print(f"정상 {ok_count}곳 / 수정 필요: {', '.join(fix_list)}")