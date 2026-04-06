# -*- coding: utf-8 -*-
import cv2
import easyocr
import database
import re
from datetime import datetime

reader = easyocr.Reader(['en'])

def nhan_dien_tu_anh(image_path):

    img = cv2.imread(image_path)

    if img is None:
        print("Kh\u00f4ng \u0111\u1ecdc \u0111\u01b0\u1ee3c \u1ea3nh")
        return None

    # ===== x\u1eed l\u00fd \u1ea3nh \u0111\u1ec3 OCR t\u1ed1t h\u01a1n =====
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (5,5), 0)

    results = reader.readtext(gray)

    if len(results) == 0:
        print("Kh\u00f4ng t\u00ecm th\u1ea5y text")
        return None

    texts = []
    boxes = []

    for (box, text, prob) in results:

        text = text.upper().replace(" ", "")

        # b\u1ecf text qu\u00e1 ng\u1eafn
        if len(text) < 3:
            continue

        texts.append(text)
        boxes.append(box)

    # gh\u00e9p text OCR
    plate_text = "".join(texts)

    # l\u00e0m s\u1ea1ch
    plate_text = plate_text.replace(".", "")
    plate_text = plate_text.replace("-", "")

    # =====  bi\u1ec3n k =====
    patterns = [
        r"[0-9]{2}[A-Z][0-9]{5}",     # 29B12345
        r"[0-9]{2}[A-Z]{2}[0-9]{5}",  # 17AA12345
    ]

    plate = None

    for p in patterns:
        match = re.search(p, plate_text)
        if match:
            plate = match.group()
            break

    if plate is None:
        print("Không nhận diện được biển số")
        return None

    print("Biển số:", plate)

    # Lưu database sẽ do main.py quyết định loại xe

    # ===== tìm bounding box =====
    xs = []
    ys = []

    for box in boxes:
        for point in box:
            xs.append(point[0])
            ys.append(point[1])

    x1 = int(min(xs))
    y1 = int(min(ys))
    x2 = int(max(xs))
    y2 = int(max(ys))

    # ===== vẽ khung =====
    cv2.rectangle(img, (x1,y1), (x2,y2), (0,255,0), 2)

    cv2.putText(
        img,
        plate,
        (x1, y1-10),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,255,0),
        2
    )

    return plate
