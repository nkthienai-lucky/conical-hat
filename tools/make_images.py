#!/usr/bin/env python3
"""Cắt ảnh sản phẩm từ img/source/*.webp: giữ trọn sản phẩm, khung vuông đồng nhất
(phần thừa được lấp bằng nền mờ cùng tông), xoá số điện thoại đóng trên ảnh gốc nếu có thể.
Chạy: python3 tools/make_images.py  (cần Pillow, numpy, opencv-python-headless)"""
import pathlib, numpy as np, cv2
from PIL import Image, ImageFilter, ImageEnhance
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC, OUT, S = ROOT/"img/source", ROOT/"img", 720

def load(n): return Image.open(SRC/f"{n}.webp").convert("RGB")

def inpaint(im, rect, dark=None, radius=6):
    a = np.array(im); x0,y0,x1,y1 = rect
    m = np.zeros(a.shape[:2], np.uint8)
    if dark is None: m[y0:y1, x0:x1] = 255
    else:
        g = a[y0:y1, x0:x1].mean(axis=2); m[y0:y1, x0:x1] = (g < dark) * 255
        m = cv2.dilate(m, np.ones((7,7), np.uint8))
    return Image.fromarray(cv2.inpaint(a, m, radius, cv2.INPAINT_TELEA))

def square(im, box):
    im = im.crop(box); w, h = im.size
    bg = im.resize((S, S), Image.LANCZOS).filter(ImageFilter.GaussianBlur(34))
    bg = ImageEnhance.Brightness(bg).enhance(.92)
    k = min(S*.94/w, S*.94/h) if max(w,h)/min(w,h) > 1.12 else min(S/w, S/h)
    fg = im.resize((max(1,int(w*k)), max(1,int(h*k))), Image.LANCZOS)
    bg.paste(fg, ((S-fg.width)//2, (S-fg.height)//2))
    return bg

def save(name, im): im.save(OUT/f"{name}.webp", quality=84, method=6)

i1, i2, i6, i7 = load(1), load(2), load(6), load(7)
i6 = inpaint(i6, (228,283,264,314), None, 5)  # góc trắng của ô chữ SDT
i3 = inpaint(load(3), (50,150,370,222), dark=95)
i5, i8 = load(5), load(8)  # thanh chữ che giữa ảnh: chọn vùng dưới thanh chữ
i4 = load(4)

J = {
 "non-lam-sung": [(i1,(0,0,258,280)), (i1,(264,0,522,280))],
 "non-bo-la":    [(i2,(0,284,260,565)), (i2,(264,284,522,565))],
 "mu-coi-la":    [(i6,(0,290,255,518)), (i6,(264,0,522,245))],
 "quat-dan-hoa": [(i3,(0,45,486,648))],
 "quat-dan-giot":[(i4,(60,250,572,579))],
 "quat-co-xep":  [(i5,(15,345,318,648))],
 "quat-la-1":    [(i7,(0,135,258,565))],
 "quat-la-2":    [(i8,(118,305,368,555))],
}
for n, items in J.items():
    for k, (im, box) in enumerate(items):
        save(n if k == 0 else f"{n}-{k+1}", square(im, box))
    print(n, len(items))
