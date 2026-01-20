# reporting.py
import os
from dataclasses import dataclass
from typing import Optional, List, Dict

# --------- PATHS / CONFIG ---------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

APP_PATH = r"C:\Users\MohammadHemaetHossai\Desktop\My_Python\TestAutomatisierung\my_python_project\tmate_gui\tmate_gui.exe"
TESSERACT_EXE = r"C:\Users\MohammadHemaetHossai\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"

SCREEN_DIR = os.path.join(BASE_DIR, "NT2_ME_9479_screens_run")
REF_DIR = os.path.join(BASE_DIR, "NT2_ME_9479_refs")

os.makedirs(SCREEN_DIR, exist_ok=True)
""" 
# Keys for each test page (internal names)
PAGE_KEYS: List[str] = [
    "Zaehler",     # Zählertest
    "Signal",
    "Provider",
    "Historie",
    "WiFiScan",
    "WiFiTest",
    "WMR",         # wM-Bus Scan
    "LMN",
    "Bluetooth",
    "Profil",
]

# Matching reference image files in NT2_ME_9479_refs
REF_IMAGES: Dict[str, str] = {
    "Zaehler":   "zaehler_test_ref.png",
    "Signal":    "signal_450_ref.png",
    "Provider":  "provider_450_ref.png",
    "Historie":  "historie_ref.png",
    "WiFiScan":  "wifi_scan_ref.png",
    "WiFiTest":  "wifi_test_ref.png",
    "WMR":       "wmr_ref.png",
    "LMN":       "lmn_ref.png",
    "Bluetooth": "bluetooth_ref.png",
    "Profil":    "profile_450_ref.png",
}

# How to leave each page (you can adjust if some use ✓ instead)
EXIT_MODE: Dict[str, str] = {
    "Zaehler":   "back",
    "Signal":    "back",
    "Provider":  "back",
    "Historie":  "back",
    "WiFiScan":  "back",      # change to "tick" if needed
    "WiFiTest":  "back",
    "WMR":       "back",
    "LMN":       "back",
    "Bluetooth": "back",
    "Profil":    "back",
}

# Keywords to look for in page titles (OCR)
TITLE_KEYWORDS: Dict[str, str] = {
    "Zaehler":   "zähl",      # Zählertest / Zählernummer
    "Signal":    "signal",
    "Provider":  "provider",
    "Historie":  "histor",
    "WiFiScan":  "wifi",
    "WiFiTest":  "wifi",
    "WMR":       "wmr",
    "LMN":       "lmn",
    "Bluetooth": "bluetooth",
    "Profil":    "profil",
}

# Screenshot diff threshold (0 = identical, ~0.1 = small change)
SCREEN_DIFF_THRESHOLD: float = 0.15


# --------- RESULT STRUCTURE ---------

@dataclass
class TestResult:
    name: str
    status: str          # "PASS" / "FAIL"
    diff: float          # average pixel difference
    notes: str = ""      # extra info (OCR, etc.)
    screenshot_run: Optional[str] = None
    screenshot_ref: Optional[str] = None


def print_summary(results):
    print("\n========== SUMMARY ==========")
    for r in results:
        print(f"{r['name']:10s}: {r['status']} (diff={r['diff']:.3f})  {r['notes']}")


# reporting.py
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from datetime import datetime

def build_pdf_report(results, path):
    c = canvas.Canvas(path, pagesize=A4)
    w, h = A4

    c.setFont("Helvetica-Bold", 18)
    c.drawString(30, h - 40, "NT2 / Metering Automation Report")

    c.setFont("Helvetica", 10)
    c.drawString(30, h - 60, "Generated: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    y = h - 100

    for r in results:
        if y < 100:
            c.showPage()
            y = h - 60
        c.setFont("Helvetica-Bold", 11)
        c.drawString(30, y, f"{r.name}: {r.status}")
        c.setFont("Helvetica", 9)
        c.drawString(150, y, f"diff={r.diff:.3f}")
        y -= 14
        c.drawString(50, y, r.notes[:120])
        y -= 16

    c.save() will be removed later"""

# reporting.py – console summary

def print_result(name, pixel_diff, ssim, status):
    print(f"{name:10s} : {status} "
          f"(pixel={pixel_diff:.3f}, ssim={ssim:.3f})")
