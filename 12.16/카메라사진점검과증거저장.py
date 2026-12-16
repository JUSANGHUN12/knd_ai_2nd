# ■ 문제  사진 3개를 읽어 실패한 파일을 걸러 내고, 정상 사진은 BGR 픽셀을 확인한 뒤 증거 이미지로 저장한다
#
# ■ 출력 예
#   1. 읽기 성공: data/cctv_day.png 320×240
#      저장 후 원본과 같은가: True
#   2. 읽기 성공: data/cctv_night.png 320×240
#      저장 후 원본과 같은가: True
#   3. 읽기 실패: data/cctv_cam9.png
#   조끼 파랑 31 초록 119 빨강 242
#   BGR: [ 31 119 242] → RGB: [242 119  31]
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import os
import cv2

# 주어진 데이터 : 마지막은 없는 파일
files = ["data/cctv_day.png", "data/cctv_night.png", "data/cctv_cam9.png"]

# 여기에 코드를 작성하세요

# 증거 이미지를 저장할 'evidence' 폴더 생성 (이미 폴더가 있어도 에러가 나지 않도록 설정)
os.makedirs("evidence", exist_ok=True)

# 성공한 사진 번호(cam1, cam2)를 매기기 위한 카운트 변수
success_count = 0

# 주간 사진 데이터를 나중에 픽셀 분석할 때 쓰기 위해 저장해 둘 변수
day_img = None

# enumerate를 사용해 1번부터 번호를 매기며 파일 경로 리스트를 하나씩 반복
for idx, path in enumerate(files, start=1):
    # 경로에 있는 이미지 파일 읽기
    img = cv2.imread(path)
    
    # 파일을 읽지 못해 값이 None인 경우
    if img is None:
        print(f"  {idx}. 읽기 실패: {path}")
        
    # 정상적으로 이미지를 읽어온 경우
    else:
        # 성공 횟수 1 증가 (cam1, cam2 이름 생성용)
        success_count += 1
        
        # shape는 (세로, 가로, 채널) 순서이므로 가로(1번)와 세로(0번) 크기를 각각 추출
        h, w = img.shape[0], img.shape[1]
        print(f"  {idx}. 읽기 성공: {path} {w}×{h}")
        
        # 첫 번째 파일(주간 사진)이라면 조끼 픽셀 확인을 위해 변수에 따로 보관
        if path == "data/cctv_day.png":
            day_img = img
            
        # 저장할 파일 경로 만들기 (예: evidence/cam1.png)
        save_path = os.path.join("evidence", f"cam{success_count}.png")
        
        # 지정된 경로에 이미지 파일로 저장
        cv2.imwrite(save_path, img)
        
        # 방금 저장한 이미지 파일을 다시 읽어오기
        reloaded = cv2.imread(save_path)
        
        # 원본 배열과 다시 읽은 배열의 모든 픽셀값이 똑같은지 비교 (모두 같으면 True)
        is_same = (img == reloaded).all()
        print(f"     저장 후 원본과 같은가: {is_same}")

# 보관해 둔 주간 사진이 정상적으로 있다면 조끼 위치 픽셀 분석 진행
if day_img is not None:
    # 배열은 [y, x] 순서이므로 x=70, y=140 위치의 픽셀(BGR 값) 추출
    bgr_pixel = day_img[140, 70]
    
    # 파랑(0), 초록(1), 빨강(2) 값을 각각 출력
    print(f"  조끼 파랑 {bgr_pixel[0]} 초록 {bgr_pixel[1]} 빨강 {bgr_pixel[2]}")
    
    # 이미지 전체의 색상 체계를 BGR에서 RGB 순서로 변환
    rgb_img = cv2.cvtColor(day_img, cv2.COLOR_BGR2RGB)
    
    # RGB로 바뀐 이미지에서 같은 위치(y=140, x=70)의 픽셀 추출
    rgb_pixel = rgb_img[140, 70]
    
    # 변환 전 BGR 배열과 변환 후 RGB 배열의 숫자가 뒤집혔는지 나란히 출력
    print(f"  BGR: {bgr_pixel} → RGB: {rgb_pixel}")
