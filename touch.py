import cv2
import numpy as np
import time


canvas_w = 1920
canvas_h = 1080
background = np.full((canvas_h, canvas_w, 3), 255, dtype=np.uint8)  # Latar putih

# Load dan resize template tangan sesuai ukuran layar
template_orig = cv2.imread('hand_template.png', cv2.IMREAD_UNCHANGED)
scale_factor = 0.55  # skala 30% dari lebar layar
template_w = int(canvas_w * scale_factor)
template_h = int(template_orig.shape[0] * (template_w / template_orig.shape[1]))
template = cv2.resize(template_orig, (template_w, template_h), interpolation=cv2.INTER_AREA)

# Hitung posisi tengah untuk template
center_x = canvas_w // 2 - template_w // 2
center_y = canvas_h // 2 - template_h // 2

# Fungsi untuk overlay gambar dengan transparansi
def overlay_image_alpha(img, img_overlay, pos):
    x, y = pos
    alpha_overlay = img_overlay[:, :, 3] / 255.0
    alpha_background = 1.0 - alpha_overlay
    for c in range(0, 3):
        img[y:y+img_overlay.shape[0], x:x+img_overlay.shape[1], c] = (
            alpha_overlay * img_overlay[:, :, c] +
            alpha_background * img[y:y+img_overlay.shape[0], x:x+img_overlay.shape[1], c]
        )

# Fungsi event klik layar
def on_touch(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        if center_x < x < center_x + template_w and center_y < y < center_y + template_h:
            # Delay 3 detik sebelum mulai
            time.sleep(2)

            # Tampilkan video
            video = cv2.VideoCapture('vid.mp4')
            while video.isOpened():
                ret_vid, frame_vid = video.read()
                if not ret_vid:
                    break
                cv2.imshow('Hand Scanner', frame_vid)
                if cv2.waitKey(30) & 0xFF == 27:
                    break
            video.release()

# Atur jendela menjadi fullscreen dan registrasi event
cv2.namedWindow('Hand Scanner', cv2.WND_PROP_FULLSCREEN)
cv2.setWindowProperty('Hand Scanner', cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
cv2.setMouseCallback('Hand Scanner', on_touch)

# Loop utama tampilan
while True:
    frame = background.copy()
    overlay_image_alpha(frame, template, (center_x, center_y))
    cv2.imshow('Hand Scanner', frame)
    if cv2.waitKey(5) & 0xFF == 27:
        break

cv2.destroyAllWindows()
