# ■ 문제  생성 함수로 이미지 크기의 배열 4장을 만들고, 그림으로 확인한 뒤 PNG 파일로 저장한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - np.zeros / np.full / np.arange / reshape / astype
#   - np.random.seed, np.random.randint
#   - plt.imshow, plt.show, plt.imsave
#   - for문, 리스트
#
# ■ 할 일
#   ① 검은 캔버스 : 세로 60 × 가로 80, uint8
#   ② 회색 캔버스 : 같은 크기, 모두 128
#   ③ 밝기 계단 : 0부터 32씩 8단계 → 2행 4열, uint8
#   ④ 가짜 CCTV 바닥 : seed 42, 80 이상 121 미만 정수, 세로 60 × 가로 80
#   ⑤ 네 배열의 이름·shape·dtype·최소·최대 출력
#   ⑥ 네 배열을 canvas_검정.png 같은 이름으로 저장 (0 = 검정, 255 = 흰색 고정)
#
# ■ 출력 예
#   검정 (60, 80) uint8 0 0
#   회색 (60, 80) uint8 128 128
#   계단 (2, 4) uint8 0 224
#   CCTV (60, 80) uint8 80 120
#   [[  0  32  64  96]
#    [128 160 192 224]]
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import numpy as np
import matplotlib.pyplot as plt

# 여기에 코드를 작성하세요
# ① 검은 캔버스('검정'): 세로 60 × 가로 80 크기의 모든 칸이 0(완전한 검정)인 uint8 배열을 만듭니다.
black = np.zeros((60, 80), dtype=np.uint8)

# ② 회색 캔버스('회색'): 같은 크기의 모든 칸이 128(중간 밝기 회색)로 채워진 uint8 배열을 만듭니다.
gray = np.full((60, 80), 128, dtype=np.uint8)

# ③ 밝기 계단('계단'): 0부터 256 미만까지 32씩 커지는 숫자 8개를 만든 뒤, 2행 4열로 모양을 바꾸고 uint8로 변환합니다.
stairs = np.arange(0, 256, 32).reshape(2, 4).astype(np.uint8)

# ④ 가짜 CCTV 바닥('CCTV'): 실행할 때마다 똑같은 난수가 나오도록 난수 시드(seed)를 42로 고정합니다.
np.random.seed(42)
# 80 이상 121 미만(80~120)의 무작위 정수로 채워진 세로 60 × 가로 80 크기의 uint8 배열을 만듭니다.
cctv = np.random.randint(80, 121, size=(60, 80), dtype=np.uint8)

# ⑤·⑥ 네 가지 배열의 이름과 실제 배열을 튜플로 묶어 하나의 리스트에 담습니다.
canvases = [
    ("검정", black),
    ("회색", gray),
    ("계단", stairs),
    ("CCTV", cctv)
]

# 리스트에 담긴 4장의 배열을 for문으로 하나씩 꺼내면서 정보 출력, 화면 표시, 파일 저장을 반복합니다.
for name, img in canvases:
    # 배열의 이름, 모양(shape), 자료형(dtype), 최솟값(.min()), 최댓값(.max())을 한 줄로 출력합니다.
    print(f"{name} {img.shape} {img.dtype} {img.min()} {img.max()}")
    
    # 밝기 밝기 범위를 0(검정)~255(흰색)로 고정(vmin, vmax)한 흑백(gray) 그림으로 화면에 준비합니다.
    plt.imshow(img, cmap="gray", vmin=0, vmax=255)
    # 준비된 그림 창을 실제로 화면에 띄워 눈으로 확인합니다.
    plt.show()
    
    # 같은 밝기 고정 기준으로 현재 폴더에 'canvas_이름.png' 형태의 PNG 이미지 파일로 저장합니다.
    plt.imsave(f"canvas_{name}.png", img, cmap="gray", vmin=0, vmax=255)

# 마지막으로 2행 4열 밝기 계단 배열의 실제 숫자 모습을 출력 형식에 맞춰 화면에 출력합니다.
print(stairs)
