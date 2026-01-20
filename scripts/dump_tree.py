import time
from pywinauto import Application, Desktop

#APP_PATH = r"C:\Users\MohammadHemaetHossai\Desktop\My_Python\TestAutomatisierung\my_python_project\tmate_gui\tmate_gui.exe"

# Start with UIA backend (important)
""" app = Application(backend="uia").start(APP_PATH, wait_for_idle=False)
time.sleep(2)

win = app.top_window() """

# 1) Attach to already running window
win = Desktop(backend="uia").window(title="Netztester")
win.wait("visible", timeout=30)
# Print the UI Automation "device tree"
win.print_control_identifiers()
