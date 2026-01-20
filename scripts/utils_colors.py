# utils_colors.py

RESET  = "\033[0m"
RED    = "\033[91m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
BLUE   = "\033[94m"
CYAN   = "\033[96m"
BOLD   = "\033[1m"

def cprint(text, color=RESET, bold=False):
    """
    Print text with color in terminal.
    Usage:
        cprint("PASS", GREEN)
        cprint("ERROR", RED, bold=True)
    """
    style = ""
    if bold:
        style += BOLD
    style += color
    print(f"{style}{text}{RESET}")
