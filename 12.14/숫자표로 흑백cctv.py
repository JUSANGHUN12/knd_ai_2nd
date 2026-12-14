import os
import numpy as np
import matplotlib.pyplot as plt

def save_gray(path, img):
    """흑백 배열을 0=검정, 255=흰색 기준으로 PNG 저장"""
    plt.imsave(path, img, cmap="gray", vmin=0, vmax=255)

# 화면 설계표 (세로 60 × 가로 80, uint8)
#   바닥        : seed 42, 95 이상 106 미만 난수
#   작업 통로    : 25~34행 전체 = 160
#   위험구역     : 40~57행, 50~77열 = 60
#   작업자 1    : 27~32행, 10~13열 = 240   (통로)
#   작업자 2    : 44~49행, 60~63열 = 240   (위험구역 안)

import os  # 폴더 생성 및 파일 경로 처리를 위해 os 모듈을 불러옵니다.
import numpy as np  # 2차원 배열과 난수 계산을 위해 NumPy를 np라는 이름으로 불러옵니다.
import matplotlib.pyplot as plt  # 배열을 이미지 파일(PNG)로 저장하기 위해 matplotlib.pyplot을 불러옵니다.

def save_gray(path, img):  # 흑백 배열을 이미지 파일로 저장해 주는 사용자 정의 함수입니다.
    """흑백 배열을 0=검정, 255=흰색 기준으로 PNG 저장"""
    plt.imsave(path, img, cmap="gray", vmin=0, vmax=255)  # 0은 검은색, 255는 흰색 기준으로 PNG 파일을 저장합니다.

# ① 화면 설계표 순서대로 칠하기 (바닥 → 통로 → 위험구역 → 작업자)
np.random.seed(42)  # 실행할 때마다 똑같은 바닥 노이즈 패턴이 나오도록 난수 시드를 42로 고정합니다.
frame = np.random.randint(95, 106, size=(60, 80), dtype=np.uint8)  # 세로 60 × 가로 80 크기에 95~105 사이의 난수를 채워 바닥 배경을 만듭니다.

frame[25:35, :] = 160        # 작업 통로: 25~34행(stop은 35)의 모든 열을 밝기 160으로 칠합니다.
frame[40:58, 50:78] = 60     # 위험구역: 40~57행, 50~77열 구간을 어두운 밝기 60으로 칠합니다.
frame[27:33, 10:14] = 240    # 작업자 1: 통로 안(27~32행, 10~13열)에 밝은 값 240으로 작업자를 표시합니다.
frame[44:50, 60:64] = 240    # 작업자 2: 위험구역 안(44~49행, 60~63열)에 밝은 값 240으로 작업자를 표시합니다.

h, w = frame.shape  # 배열의 크기 (60, 80)을 세로(h=60)와 가로(w=80) 변수에 나누어 담습니다.
print(f"화면: 가로 {w} x 세로 {h}, {frame.dtype}, 칸 {frame.size}개")  # 가로×세로 크기, 자료형(uint8), 전체 픽셀 수(4800개)를 출력합니다.

# ② 위험구역을 잘라 복사 후 작업자 감지 판정하기
y1, y2 = 40, 58  # 위험구역의 시작 행(40)과 끝 행+1(58)을 변수에 저장합니다.
x1, x2 = 50, 78  # 위험구역의 시작 열(50)과 끝 열+1(78)을 변수에 저장합니다.
danger_roi = frame[y1:y2, x1:x2].copy()  # 위험구역만 잘라낸 뒤 원본 보호를 위해 .copy()로 독립된 복사본을 만듭니다.

threshold = 230  # 작업자 감지를 판정할 밝기 기준값(임계값)을 230으로 설정합니다.
max_val = danger_roi.max()  # 잘라낸 위험구역 안에서 가장 밝은 픽셀 값(.max())을 찾습니다.
print(f"위험구역: {danger_roi.shape}, 가장 밝은 값 {max_val}, 기준 {threshold}")  # 위험구역 크기 (18, 28)와 최댓값(240), 기준값(230)을 출력합니다.

if max_val >= threshold:  # 위험구역 안의 가장 밝은 값이 기준값 230 이상인지 검사합니다.
    print("판정: 위험구역 안 작업자 감지")  # 230 이상이면 작업자가 침입한 것으로 판정해 출력합니다.
else:  # 가장 밝은 값이 230 미만일 경우 실행됩니다.
    print("판정: 위험구역 이상 없음")  # 작업자가 없는 정상 상태임을 출력합니다.

# ③ 표시용 사본에 위험구역 테두리(255) 그리기
frame_marked = frame.copy()  # 원본 화면을 훼손하지 않기 위해 전체 화면을 복제한 표시용 사본을 만듭니다.
frame_marked[y1, x1:x2] = 255      # 위쪽 테두리: 시작 행(40행)의 50~77열을 흰색(255)으로 칠합니다.
frame_marked[y2 - 1, x1:x2] = 255  # 아래쪽 테두리: 마지막 행(57행 = y2 - 1)의 50~77열을 흰색(255)으로 칠합니다.
frame_marked[y1:y2, x1] = 255      # 왼쪽 테두리: 40~57행의 시작 열(50열)을 흰색(255)으로 칠합니다.
frame_marked[y1:y2, x2 - 1] = 255  # 오른쪽 테두리: 40~57행의 마지막 열(77열 = x2 - 1)을 흰색(255)으로 칠합니다.

print(f"원본 테두리 자리: {frame[y1, x1]} / 표시본: {frame_marked[y1, x1]}")  # 좌상단 모서리(40행 50열) 값이 원본은 60, 표시본은 255임을 비교 출력합니다.

# ④ 폴더 생성 후 이미지 3장 저장 및 파일 목록 출력하기
save_dir = "safety_note/day11"  # 결과 이미지를 저장할 폴더 경로를 문자열로 지정합니다.
os.makedirs(save_dir, exist_ok=True)  # 폴더가 없으면 새로 만들고, 이미 있어도 오류 없이 넘어가도록 설정합니다.

save_gray(os.path.join(save_dir, "frame.png"), frame)                # 원본 CCTV 화면을 frame.png로 저장합니다.
save_gray(os.path.join(save_dir, "frame_marked.png"), frame_marked)  # 테두리가 표시된 사본을 frame_marked.png로 저장합니다.
save_gray(os.path.join(save_dir, "danger_roi.png"), danger_roi)      # 잘라낸 위험구역 이미지를 danger_roi.png로 저장합니다.

saved_files = sorted(os.listdir(save_dir))  # 폴더 안에 저장된 파일 이름 목록을 불러와 가나다(알파벳) 순으로 정렬합니다.
print(f"저장: {saved_files}")  # 저장 완료된 파일 목록 리스트를 출력합니다.

# ⑤ [운영 메모] 기준 230의 이유와 오인 가능성 한 줄 출력하기
print("[운영 메모] 기준 230은 작업자 밝기 240에 맞춘 값이다. 흰 안전모, 조명 반사도 230을 넘으면 작업자로 오인할 수 있다.")  # 임계값 설정 근거와 한계점을 요약한 운영 메모를 출력합니다.