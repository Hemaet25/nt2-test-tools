# utils_scroll.py – FINAL QML SCROLLER (FIXED)

from pywinauto import Desktop, mouse
from time import sleep

# -------------------------------------------------
# WINDOW ACCESS
# -------------------------------------------------

def get_win():
    win = Desktop(backend="uia").window(class_name="Main_QMLTYPE_16")
    win.wait("visible", timeout=10)
    win.set_focus()
    return win


# -------------------------------------------------
# SCROLLBAR HELPERS
# -------------------------------------------------

def _get_scrollbar(win):
    """Return vertical scrollbar if present, else None."""
    bars = win.descendants(control_type="ScrollBar")
    if not bars:
        return None
    # vertical scrollbar is usually the tall one
    return bars[0]


def _scrollbar_at_bottom(scrollbar):
    """Detect if scrollbar is already at bottom."""
    try:
        val = scrollbar.get_value()
        lo, hi = scrollbar.get_range()
        return val >= hi - 1
    except Exception:
        # If UIA doesn't expose values, assume NOT at bottom
        return False


# -------------------------------------------------
# SCROLL ACTION
# -------------------------------------------------

def drag_scrollbar_down(win, amount=120):
    """
    Scroll by dragging the scrollbar thumb downward.
    Safer than mouse.wheel() for QML apps.
    """
    rect = win.rectangle()
    sb_x = rect.right - 15  # scrollbar x-position

    start_y = int(rect.top + rect.height() * 0.40)
    end_y   = start_y + amount

    mouse.press(coords=(sb_x, start_y))
    mouse.move(coords=(sb_x, end_y))
    mouse.release(coords=(sb_x, end_y))


def wheel_scroll_win(win, steps=3):
    # Convert wheel steps to drag distance
    drag_scrollbar_down(win, amount=steps * 40)


# -------------------------------------------------
# MAIN TILE FINDER (FIXED)
# -------------------------------------------------

""" def locate_tile_with_scroll(target_name, build_map_fn, max_scrolls=8):
    
   # Locate a menu tile by name.
    #Scrolls down safely and STOPS at bottom.
    

    last_menu_keys = None

    for attempt in range(max_scrolls):
        win = get_win()
        menu = build_map_fn(win)

        # --- FOUND ---
        if target_name in menu:
            print(f"[FIND] Found '{target_name}' after {attempt} scrolls.")
            return menu[target_name]

        # --- NO CHANGE GUARD (prevents infinite loop) ---
        menu_keys = tuple(menu.keys())
        if menu_keys == last_menu_keys:
            print("[SCROLL] Menu unchanged → reached bottom.")
            break
        last_menu_keys = menu_keys

        # --- SCROLLBAR CHECK ---
        sb = _get_scrollbar(win)
        if sb and _scrollbar_at_bottom(sb):
            print("[SCROLL] Scrollbar already at bottom.")
            break

        print(f"[FIND] '{target_name}' not visible → scrolling down…")
        wheel_scroll_win(win, steps=6)
        sleep(0.5)

    print(f"[FIND] Tile '{target_name}' NOT FOUND.")
    return None """

def locate_tile_with_scroll(target_name, build_map_fn, max_scrolls=6):
    """
    Find a tile, scrolling if needed.
    ALWAYS rebuild menu after scroll.
    """

    #from utils_scroll import reset_scroll_cache, update_last_menu_map

    for attempt in range(max_scrolls):
        win = get_win()

        # Always build fresh menu
        menu = build_map_fn(win)
        update_last_menu_map(menu)

        if target_name in menu:
            print(f"[FIND] Found '{target_name}' after {attempt} scrolls.")
            return menu[target_name]

        print(f"[FIND] '{target_name}' not visible → scrolling down…")

        # Scroll
        wheel_scroll_win(win, steps=6)
        sleep(0.6)

        # 🔥 VERY IMPORTANT
        reset_scroll_cache()

    print(f"[FIND] Tile '{target_name}' NOT FOUND.")
    return None


# -------------------------------------------------
# CACHE CONTROL (USED BY main.py)
# -------------------------------------------------

_LAST_MENU_MAP = None

def update_last_menu_map(menu):
    global _LAST_MENU_MAP
    #_LAST_MENU_MAP = tuple(menu.keys())
    _LAST_MENU_MAP = menu
    print("[SCROLL] Cache updated")

def reset_scroll_cache():
    global _LAST_MENU_MAP
    _LAST_MENU_MAP = None
    print("[SCROLL] Cache reset")

def scroll_home_once(win):
    """
    Scroll down slightly to reveal next row of tiles.
    """
    rect = win.rectangle()
    x = rect.right - 20   # scrollbar area
    y_start = rect.top + int(rect.height() * 0.40)
    y_end   = rect.top + int(rect.height() * 0.70)

    from pywinauto import mouse
    mouse.press(coords=(x, y_start))
    mouse.move(coords=(x, y_end))
    mouse.release(coords=(x, y_end))

def detect_right_scrollbar(win) -> bool:
    """
    Detect whether a vertical scrollbar exists on the right side.
    Works for QML-based NT2 UI.
    """
    try:
        scrollbars = win.descendants(control_type="ScrollBar")
        for sb in scrollbars:
            r = sb.element_info.rectangle
            win_rect = win.rectangle()

            # Right-side vertical scrollbar
            if r.left > win_rect.right - 40 and r.height() > 200:
                return True
    except Exception:
        pass

    return False

def locate_tile_no_scroll(target_name, build_map_fn):
    """
    Locate a tile on the CURRENT screen only.
    Does NOT scroll.
    """
    win = get_win()
    menu = build_map_fn(win)

    if target_name in menu:
        print(f"[FIND] Found '{target_name}' on current page.")
        return menu[target_name]

    print(f"[FIND] '{target_name}' NOT FOUND on current page.")
    return None
