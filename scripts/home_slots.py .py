# home_slots.py – fixed home screen slot coordinates

HOME_SLOTS = {
    "WMR_SLOT": (46, 888, 326, 1088),   # left bottom
    "LMN_SLOT": (336, 888, 616, 1088),  # right bottom
}


def slot_center(rect):
    l, t, r, b = rect
    return (l + r) // 2, (t + b) // 2
