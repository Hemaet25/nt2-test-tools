# main.py – FINAL CLEAN NT2 AUTOMATION

import os
import time
from pywinauto import Desktop , mouse
from config_nt2 import *
from test_navigation import get_win, get_menu_map, exit_page
from utils_scroll import locate_tile_with_scroll
from compare_masked import compare_page
from reporting import print_result
from utils_colors import cprint, RED, GREEN, YELLOW
from close_existing_app import close_existing_app
from test_home_screen_Testcase import test_home_screen
from utils_scroll import  reset_scroll_cache , locate_tile_no_scroll , update_last_menu_map

#from home_slots import HOME_SLOTS, slot_center

def start_app():
    import subprocess
    close_existing_app()
    p = subprocess.Popen(APP_PATH)
    time.sleep(3)
    return p

def stop_app(p):
    p.terminate()
    time.sleep(1)
    if p.poll() is None:
        p.kill()

def print_result(name, pixel, ssim, status, logfile="test_results.log"):
    line = f"{name:10s} : {status} (pixel={pixel:.3f}, ssim={ssim:.3f})"
    print(line)

    # Append to file
    with open(logfile, "a", encoding="utf-8") as f:
        f.write(line + "\n")

def test_page(name, build_map):
    win = get_win()
    tile = locate_tile_with_scroll(name, build_map)

    if tile is None:
        print_result(name, -1, -1, "FAIL (not found)")
        return

    r = tile.element_info.rectangle
    print(f"[OPEN] {name} at {r}")
    tile.click_input()
    time.sleep(1)

    win = get_win()
    #run_path = os.path.join(RUN_DIR, f"{name.lower()}_page.png")
    run_path = os.path.join(RUN_DIR, f"{name.lower()}_{int(time.time())}.png")
    win.capture_as_image().save(run_path)

    ref_path = os.path.join(REF_DIR, REF_IMAGES[name])
    pixel_diff, ssim_score = compare_page(run_path, ref_path)

    status = "PASS"
    if pixel_diff > PIXEL_DIFF_THRESHOLD or ssim_score < SSIM_THRESHOLD:
        status = "FAIL"

    exit_page(name, win)
   # exit_page(win, name)
    print_result(name, pixel_diff, ssim_score, status)


""" def main():
    p = start_app()
    time.sleep(3)

    try:
        win = get_win()
         # --- HOME SCREEN TEST ---
        if not test_home_screen():
            cprint("Stopping tests due to home screen failure.", RED, bold=True)
            return
        #------------- HHOME SCREEN TEST ---
        build_map = lambda w: get_menu_map(w)

        for name in REF_IMAGES.keys(): 
            if name == "Bluetooth":
               cprint(f"Warning: test should stop before {name}", YELLOW, bold=True)
               break
            else:   
                test_page(name, build_map)

    finally:
        stop_app(p)
        cprint("Netztester closed.", GREEN) """

def main():
    p = start_app()
    time.sleep(3)

    try:
        win = get_win()

        # =====================================================
        # 1️⃣ HOME SCREEN – PAGE 1 SCREENSHOT
        # =====================================================
        home_page1_path = os.path.join(RUN_DIR, "home_page1.png")
        win.capture_as_image().save(home_page1_path)
        cprint(f"[HOME] Saved page 1 screenshot → {home_page1_path}", YELLOW)

        # =====================================================
        # 2️⃣ CHECK SCROLLBAR → PAGE 2 SCREENSHOT
        # =====================================================
        from test_home_screen_Testcase import detect_right_scrollbar
        from utils_scroll import wheel_scroll_win

        has_scrollbar = detect_right_scrollbar(win)

        if has_scrollbar:
            cprint("[HOME] Scrollbar detected → scrolling down", YELLOW)

            # Scroll down
            wheel_scroll_win(win, steps=6)
            time.sleep(1)
            reset_scroll_cache()   # 🔥 THIS IS THE KEY FIX
            # Capture page 2
            home_page2_path = os.path.join(RUN_DIR, "home_page2.png")
            win.capture_as_image().save(home_page2_path)
            cprint(f"[HOME] Saved page 2 screenshot → {home_page2_path}", YELLOW)

            # 🔁 Scroll BACK UP so navigation starts clean
            cprint("[HOME] Scrolling back up to page 1", YELLOW)
            wheel_scroll_win(win, steps=-6)
            time.sleep(1)

        else:
            cprint("[HOME] No scrollbar → single page only", GREEN)

        # =====================================================
        # 3️⃣ LOGICAL HOME SCREEN TEST (OCR + ICON CHECK)
        # =====================================================
        if not test_home_screen(capture_only=True):
            cprint("Stopping tests due to home screen failure.", RED, bold=True)
            return

        # =====================================================
        # 4️⃣ PAGE TESTS (NORMAL FLOW)
        # =====================================================
        build_map = lambda w: get_menu_map(w)

        for name in REF_IMAGES.keys():
            """ if name == "Bluetooth":
                cprint(f"Warning: test should stop before {name}", YELLOW, bold=True)
                break """

            #test_page(name, build_map)

        # -------- PAGE 1 --------
        for name in PAGE_1_TILES:
           test_page(name, build_map)

        # -------- PAGE 2 --------
        if has_scrollbar:   # result from test_home_screen
             cprint("[MAIN] Scrolling to page 2", YELLOW)
             # Scroll down
             wheel_scroll_win(win, steps=6)
             time.sleep(1)
             # Scroll once

            # IMPORTANT: rebuild menu map AFTER scroll
             win2 = get_win()
             menu2 = get_menu_map(win2)

             update_last_menu_map(menu2)
             # Now find page-2 tiles WITHOUT scrolling
        for name in ["Bluetooth", "Profil"]:
            tile = locate_tile_no_scroll(name, lambda w: menu2)

            if tile is None:
               print_result(name, -1, -1, "FAIL (not found)")
               continue
            test_page(name, lambda w: menu2)   

    finally:
        stop_app(p)
        cprint("Netztester closed.", GREEN)



if __name__ == "__main__":
    main()
