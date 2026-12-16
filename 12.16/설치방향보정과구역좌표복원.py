import cv2

# 주어진 데이터 : 카메라 → (사진, 설치 상태, 그 화면에서 찾은 작업자 박스)
base = cv2.imread("data/cctv_day.png")               # 바르게 설치된 기준 화면
worker = base[106:200, 60:82]                         # 기준 화면의 작업자
cameras = {"CAM01": ("data/cctv_day.png", "normal", (60, 106, 82, 200)),
           "CAM02": ("data/cam_mirror.png", "mirror", (238, 106, 260, 200)),
           "CAM05": ("data/cam_upside.png", "upside", (238, 40, 260, 134))}

# 여기에 코드를 작성하세요

def fix_view(img, mode):
    if mode == "mirror":
        return cv2.flip(img, 1)
    elif mode == "upside":
        return cv2.rotate(img, cv2.ROTATE_180)
    return img

def fix_box(box, mode, w, h):
    x1, y1, x2, y2 = box
    if mode == "mirror":
        return (w - x2, y1, w - x1, y2)
    elif mode == "upside":
        return (w - x2, h - y2, w - x1, h - y1)
    return (x1, y1, x2, y2)

h, w = base.shape[:2]

for cam, (path, mode, box) in cameras.items():
    img = cv2.imread(path)
    fixed_img = fix_view(img, mode)
    fixed_box = fix_box(box, mode, w, h)
    
    fx1, fy1, fx2, fy2 = fixed_box
    crop_worker = fixed_img[fy1:fy2, fx1:fx2]
    
    same_screen = (fixed_img == base).all()
    same_worker = (crop_worker == worker).all()
    
    print(f"{cam} {mode}: {box} → {fixed_box}")
    print(f"  화면 일치 {same_screen} / 작업자 일치 {same_worker}")

cam5_path, cam5_mode, cam5_box = cameras["CAM05"]
cam5_fixed = fix_view(cv2.imread(cam5_path), cam5_mode)
ox1, oy1, ox2, oy2 = cam5_box
wrong_crop = cam5_fixed[oy1:oy2, ox1:ox2]

print(f"좌표를 안 고치면 평균 {wrong_crop.mean():.1f} (작업자 {worker.mean():.1f})")