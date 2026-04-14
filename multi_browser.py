import math
import threading
import time
import tkinter as tk
from playwright.sync_api import sync_playwright


def calc_grid(n):
    cols = math.ceil(math.sqrt(n))
    rows = math.ceil(n / cols)
    return rows, cols


def get_screen_size():
    root = tk.Tk()
    root.withdraw()
    w = root.winfo_screenwidth()
    h = root.winfo_screenheight()
    root.destroy()
    return w, h


def worker(index, total, row, run_automation, username, password, donvi, scale):
    time.sleep(index * 0.3)

    playwright = sync_playwright().start()

    rows, cols = calc_grid(total_threads)
    screen_w, screen_h = get_screen_size()

    scale = float(scale)

    cell_w = int((screen_w // cols) * scale)
    cell_h = int((screen_h // rows) * scale)

    row = index // cols
    col = index % cols

    x = col * (screen_w // cols)
    y = row * (screen_h // rows)

    browser = playwright.chromium.launch(
        headless=False,
        args=[
            f'--window-position={x},{y}',
            f'--window-size={cell_w},{cell_h}'
        ]
    )

    context = browser.new_context(
        viewport={"width": cell_w, "height": cell_h}
    )

    page = context.new_page()

    run_automation(page, username, password, donvi)


def run_multi_browser(data, run_automation, username, password, donvi, scale):
    threads = []

    for index, row in enumerate(data):
        t = threading.Thread(
            target=worker,
            args=(index, len(data), row, run_automation, username, password, donvi, scale)
        )
        t.start()
        threads.append(t)

    for t in threads:
        t.join()