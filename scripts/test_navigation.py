# test_navigation.py – open tiles + screenshot

from time import sleep
from pywinauto import Desktop

from config_nt2 import RUN_DIR, REF_IMAGES, REF_DIR
from utils_scroll import locate_tile_with_scroll
from compare_masked import compare_page
from config_nt2 import EXIT_MODE, PIXEL_DIFF_THRESHOLD, SSIM_THRESHOLD


def get_win():
    win = Desktop(backend="uia").window(class_name="Main_QMLTYPE_16")
    win.wait("visible")
    win.set_focus()
    return win


def get_menu_map(win):
    buttons = win.descendants(control_type="Button")
    tiles = []

    for b in buttons:
        r = b.element_info.rectangle
        if r.top > 150 and (r.bottom - r.top) > 150:
            tiles.append(b)

    tiles.sort(key=lambda x: (x.element_info.rectangle.top,
                              x.element_info.rectangle.left))

    logical = [
        "Zaehler", "Signal",
        "Provider", "Historie",
        "WiFiScan", "WiFiTest",
        "WMR", "LMN",
        "Bluetooth", "Profil"
    ]

    return {name: btn for name, btn in zip(logical, tiles)}


def exit_page(name, win):
    rect = win.rectangle()
    bx = rect.left + 60
    by = rect.bottom - 60

    tx = rect.right - 60
    ty = rect.bottom - 60

    if EXIT_MODE.get(name) == "tick":
        print(f"[EXIT] {name}: tick")
        from pywinauto import mouse
        mouse.click(coords=(tx, ty))
    else:
        print(f"[EXIT] {name}: back")
        from pywinauto import mouse
        mouse.click(coords=(bx, by))

    sleep(1)
