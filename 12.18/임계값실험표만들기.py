import os
import csv
import cv2

# 주어진 데이터
gray = cv2.imread("data/cctv_noise.png", cv2.IMREAD_GRAYSCALE)
helmets = [(63, 108, 77, 120), (192, 150, 204, 160)]   # 안전모 (x1, y1, x2, y2)
window = (228, 8, 302, 52)                             # 창문
FOLDER = os.path.join("safety_note", "day15")

# 여기에 코드를 작성하세요

# 이진화 전에 흰 점·검은 점 잡음을 줄이고 경계를 살리기 위해 5×5 중앙값 블러를 적용합니다.
blurred = cv2.medianBlur(gray, 5)
# 안전모 두 영역의 전체 넓이(픽셀 수) 합계를 구하기 위해 0으로 초기화합니다.
total_helmet = 0
# 두 안전모의 좌표 (x1, y1, x2, y2)를 하나씩 꺼내 반복합니다.
for x1, y1, x2, y2 in helmets:
    # (가로 길이 × 세로 길이)로 각 안전모 영역의 픽셀 수를 계산해 누적합니다.
    total_helmet += (x2 - x1) * (y2 - y1)

# 창문 좌표 튜플에서 (wx1, wy1, wx2, wy2)를 각각 꺼내 변수에 나눕니다.
wx1, wy1, wx2, wy2 = window
# CSV 파일에 쓸 실험 결과 행들을 모아둘 빈 리스트를 만듭니다.
rows = []
# 조건을 통과해 '사용 가능' 판정을 받은 임계값들을 모아둘 빈 리스트를 만듭니다.
good = []

# 임계값을 110부터 250까지 20씩 키워가며(총 8단계) t에 넣어 반복합니다.
for t in range(110, 251, 20):
    # 블러 이미지에서 현재 임계값 t보다 밝은 픽셀은 255(흰색), 나머지는 0(검정)으로 이진화합니다.
    _, binary = cv2.threshold(blurred, t, 255, cv2.THRESH_BINARY)
    # 현재 임계값에서 안전모 영역 안에 잡힌 흰색 픽셀 수를 더하기 위해 0으로 초기화합니다.
    helmet_cnt = 0
    # 두 안전모의 좌표를 하나씩 꺼내 반복합니다.
    for x1, y1, x2, y2 in helmets:
        # 배열은 [세로(y), 가로(x)] 순서이므로 안전모 영역만 잘라 흰색(0이 아닌) 픽셀 수를 누적합니다.
        helmet_cnt += cv2.countNonZero(binary[y1:y2, x1:x2])

    # 창문 영역만 잘라내어 창문 안에서 잡힌 흰색 픽셀 수를 셉니다.
    window_cnt = cv2.countNonZero(binary[wy1:wy2, wx1:wx2])
    # 전체 흰색 픽셀 수에서 안전모 픽셀과 창문 픽셀을 빼서 순수 오검출 픽셀 수를 구합니다.
    false_pos = cv2.countNonZero(binary) - helmet_cnt - window_cnt
    # (안전모 검출 픽셀 수 ÷ 안전모 전체 픽셀 수 × 100)으로 안전모 검출률(%)을 계산합니다.
    rate = helmet_cnt / total_helmet * 100

    # 검출률이 90% 이상이고 오검출이 100픽셀 이하인지 검사합니다.
    if rate >= 90 and false_pos <= 100:
        # 두 조건을 모두 만족하면 판정을 '사용 가능'으로 정합니다.
        status = "사용 가능"
        # 현재 임계값 t를 사용 가능한 값 목록(good)에 추가합니다.
        good.append(t)
    # 두 조건 중 하나라도 만족하지 못하면 실행합니다.
    else:
        # 판정을 '제외'로 정합니다.
        status = "제외"

    # 현재 임계값, 소수점 첫째 자리 검출률(%), 오검출 픽셀 수, 판정 결과를 출력합니다.
    print(f"{t} 검출률 {rate:.1f}% 오검출 {false_pos} {status}")
    # CSV 파일에 기록할 한 줄 데이터를 리스트로 묶어 rows에 추가합니다.
    rows.append([t, f"{rate:.1f}%", false_pos, status])

# 결과 폴더(FOLDER)를 만듭니다 (이미 폴더가 있어도 오류 없이 넘어감).
os.makedirs(FOLDER, exist_ok=True)
# 저장할 CSV 파일의 전체 경로("safety_note/day15/threshold_log.csv")를 만듭니다.
csv_path = os.path.join(FOLDER, "threshold_log.csv")
# 엑셀에서 한글이 깨지지 않도록 utf-8-sig 인코딩과 빈 줄 방지(newline="") 옵션으로 파일을 엽니다.
with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
    # CSV 파일에 데이터를 쓸 writer 객체를 만듭니다.
    writer = csv.writer(f)
    # 첫 번째 줄에 열 이름(헤더)을 기록합니다.
    writer.writerow(["임계값", "검출률", "오검출", "판정"])
    # 모아둔 8단계 실험 결과 행들을 한꺼번에 CSV 파일에 기록합니다.
    writer.writerows(rows)

# 사용 가능한 임계값 구간의 첫 값(good[0])과 끝 값(good[-1])을 출력합니다.
print(f"사용 가능한 구간: {good[0]} ~ {good[-1]}")
# 사용 가능한 값들 중 가운데 위치(len(good) // 2)에 있는 임계값을 최종 선택값으로 고릅니다.
choice = good[len(good) // 2]
# 최종 선택한 임계값과 가운데 값을 고른 이유를 한 줄로 출력합니다.
print(f"선택: {choice} - 구간의 가운데라 밝기가 조금 변해도 여유가 있다")