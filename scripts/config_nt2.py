# config_nt2.py – NT2 paths & settings

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

APP_PATH = r"C:\Users\MohammadHemaetHossai\Desktop\My_Python\TestAutomatisierung\my_python_project\tmate_gui\tmate_gui.exe"

EXPECTED_HOME = {
    "min_icon_count": 6,     # or 8/10 depending on your device config
    "has_scrollbar": True,   # optional check
    "required_icons": [
        "zaehlertest",
        "signal",
        "provider",
        "historie",
        "wifiscan",
        "wifitest",
        "wmr",
        "lmn",
        "bluetooth",
        "profil",
    ]
}



REF_DIR = os.path.join(BASE_DIR, "NT2_ME_9479_refs")
RUN_DIR = os.path.join(BASE_DIR, "NT2_ME_9479_screens_run")
os.makedirs(RUN_DIR, exist_ok=True)

REF_IMAGES = {
    #"Zaehler": "zaehler_test_ref.png",
    "Zaehler": "zaehler_test_ref_2ndtab.png",
    "Signal": "signal_450_ref.png",
    "Provider": "provider_450_ref.png",
    "Historie": "historie_ref.png",
    "WiFiScan": "wifi_scan_ref.png",
    "WiFiTest": "wifi_test_ref.png",
    "WMR": "wmr_ref.png",
    "LMN": "lmn_ref.png",
    "Bluetooth": "bluetooth_ref.png",
    "Profil": "profile_450_ref.png"
}

EXIT_MODE = {
    "Zaehler": "back",
    "Signal": "back",
    "Provider": "back",
    "Historie": "back",
    "WiFiScan": "tick",
    "WiFiTest": "back",
    "WMR": "back",
    "LMN": "back",
    "Bluetooth": "tick",
    "Profil": "back",
}

PIXEL_DIFF_THRESHOLD = 0.15
SSIM_THRESHOLD = 0.60

PAGE_1_TILES = [
    "Zaehler", "Signal", "Provider", "Historie",
    "WiFiScan", "WiFiTest", "WMR", "LMN"
]

PAGE_2_TILES = [
    "Bluetooth", "Profil"
]
