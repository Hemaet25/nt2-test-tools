from pywinauto import Desktop
import psutil
import time
import os
import signal


def close_existing_app():
    """
    Close any existing Netztester windows BEFORE starting a new test.
    Prevents duplicate window errors.
    """

    print("[CLEANUP] Checking for existing Netztester windows...")

    # --- Try close by window class ---
    windows = Desktop(backend="uia").windows(class_name="Main_QMLTYPE_16")
    for w in windows:
        try:
            print("[CLEANUP] Closing existing window...")
            w.close()
        except:
            pass

    # --- Try kill by process name if needed ---
    PROC_NAMES = ["Netztester.exe", "tmate_gui.exe"]

    for proc in psutil.process_iter(['pid', 'name']):
        try:
            if proc.info['name'] in PROC_NAMES:
                print(f"[CLEANUP] Killing existing process: {proc.info['name']} (PID {proc.info['pid']})")
                proc.kill()
        except:
            pass

    time.sleep(1)
    print("[CLEANUP] Done.")
