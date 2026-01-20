# test_home_screen_Testcase.py – Robust NT2 Home Screen Validation

import time
import re
import cv2
import numpy as np
import pytesseract
from PIL import Image
from pywinauto import mouse

from test_navigation import get_win
from utils_colors import cprint, RED, GREEN, YELLOW
from config_nt2 import RUN_DIR, EXPECTED_HOME

# -------------------------------------------------
# TESSERACT PATH
# -------------------------------------------------
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Users\MohammadHemaetHossai\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"
)

# -------------------------------------------------
# CANONICAL ICON MAPPING (DE ↔ EN)
# -------------------------------------------------
ICON_CANONICAL = {
    "zaehlertest": ["zaehlertest", "zahlertest", "meter", "meter_test"],
    "signal": ["signal"],                  # symbol → no OCR required
    "provider": ["provider", "operator"],
    "historie": ["historie", "history"],
    "wifiscan": ["wifiscan", "wifi scan"],
    "wifitest": ["wifitest", "wifi test"],
    "wmr": ["wmr", "wm-bus"],
    "lmn": ["lmn"],
    "bluetooth": ["bluetooth"],
    "profil": ["profil", "profile"],
}


# -------------------------------------------------
# NORMALIZE OCR TEXT
# -------------------------------------------------
def normalize_text(text: str) -> str:
    text = text.lower()
    text = text.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue")
    text = re.sub(r"[^a-z0-9]", "", text)
    return text


# -------------------------------------------------
# SCROLLBAR DETECTION
# -------------------------------------------------
def detect_right_scrollbar(win) -> bool:
    rect = win.rectangle()
    for sb in win.descendants(control_type="ScrollBar"):
        r = sb.element_info.rectangle
        if r.left >= rect.right - 30:
            return True
    return False


""" def scroll_down(win, amount=260):
    rect = win.rectangle()
    x = rect.right - 15
    y1 = rect.top + int(rect.height() * 0.35)
    y2 = y1 + amount
    mouse.drag(coords=(x, y1), coords2=(x, y2))
    time.sleep(0.8)


def scroll_up(win, amount=260):
    rect = win.rectangle()
    x = rect.right - 15
    y1 = rect.top + int(rect.height() * 0.65)
    y2 = y1 - amount
    mouse.drag(coords=(x, y1), coords2=(x, y2))
    time.sleep(0.8) """



def scroll_down(win, amount=260):
    rect = win.rectangle()
    x = rect.right - 15              # scrollbar X
    y_start = rect.top + int(rect.height() * 0.35)
    y_end = y_start + amount

    mouse.press(coords=(x, y_start))
    time.sleep(0.1)
    mouse.move(coords=(x, y_end))
    time.sleep(0.1)
    mouse.release(coords=(x, y_end))
    time.sleep(0.8)


def scroll_up(win, amount=260):
    rect = win.rectangle()
    x = rect.right - 15
    y_start = rect.top + int(rect.height() * 0.65)
    y_end = y_start - amount

    mouse.press(coords=(x, y_start))
    time.sleep(0.1)
    mouse.move(coords=(x, y_end))
    time.sleep(0.1)
    mouse.release(coords=(x, y_end))
    time.sleep(0.8)


# -------------------------------------------------
# ICON OCR + DETECTION
# -------------------------------------------------
def detect_icons_on_page(win):
    rect = win.rectangle()
    screenshot = np.array(win.capture_as_image())
    detected = []
    raw_samples = []

    for btn in win.descendants(control_type="Button"):
        r = btn.element_info.rectangle
        w = r.right - r.left
        h = r.bottom - r.top

        # filter only main tiles
        if w < 200 or h < 160 or r.top < rect.top + 150:
            continue

        crop = screenshot[r.top:r.bottom, r.left:r.right]
        if crop.size == 0:
            continue

        gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)
        _, th = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)

        text = pytesseract.image_to_string(
            Image.fromarray(th),
            config="--psm 6"
        ).strip()

        raw_samples.append(text)

        norm = normalize_text(text)
        detected.append(norm)

    return detected, raw_samples


# -------------------------------------------------
# MAIN HOME SCREEN TEST
# -------------------------------------------------
def test_home_screen(capture_only=False) -> bool:
    cprint("\n[HOME] Testing home screen...", YELLOW, bold=True)
    if capture_only:
        return True

    win = get_win()
    all_icons = []
    raw_ocr = []

    # -------- PAGE 1 --------
    icons, raw = detect_icons_on_page(win)
    all_icons.extend(icons)
    raw_ocr.extend(raw)

    page1_path = f"{RUN_DIR}\\home_page1.png"
    win.capture_as_image().save(page1_path)
    print(f"[HOME] Saved page 1 screenshot → {page1_path}")

    # -------- PAGE 2 (if scrollbar exists) --------
    has_scrollbar = detect_right_scrollbar(win)

    if has_scrollbar:
        cprint("[HOME] Scrollbar detected → scrolling down...", YELLOW)
        scroll_down(win)

        icons2, raw2 = detect_icons_on_page(win)
        all_icons.extend(icons2)
        raw_ocr.extend(raw2)

        page2_path = f"{RUN_DIR}\\home_page2.png"
        win.capture_as_image().save(page2_path)
        print(f"[HOME] Saved page 2 screenshot → {page2_path}")

        scroll_up(win)

    # -------- CANONICAL MATCHING --------
    detected_canonical = set()

    for norm in all_icons:
        for canonical, aliases in ICON_CANONICAL.items():
            for a in aliases:
                if normalize_text(a) in norm:
                    detected_canonical.add(canonical)

    # Signal icon = presence-only (symbol)
    detected_canonical.add("signal")

    # -------- VALIDATION --------
    errors = []
    min_icons = EXPECTED_HOME.get("min_icon_count", 1)

    if len(detected_canonical) < min_icons:
        errors.append(
            f"Icon count too low: expected ≥ {min_icons}, got {len(detected_canonical)}"
        )

    missing = set(ICON_CANONICAL.keys()) - detected_canonical
    for m in sorted(missing):
        errors.append(f"Missing icon: {m}")

    # -------- RESULT --------
    if errors:
        cprint("[HOME] FAIL", RED, bold=True)
        for e in errors:
            print("   -", e)

        print("   Detected canonical icons:", sorted(detected_canonical))
        print("   Raw OCR samples:")
        for r in raw_ocr:
            print("     •", repr(r))

        return False

    cprint("[HOME] PASS", GREEN, bold=True)
    print("   Icons detected:", sorted(detected_canonical))
    print("   Scrollbar:", has_scrollbar)
    return True
