from playwright.sync_api import sync_playwright
from automation import run_automation
import threading
import ui

def start_run():
    threading.Thread(target = run_XuatHoaDon).start()

def run_XuatHoaDon():
    playwright = sync_playwright().start()

    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    username_value = ui.username.get()
    password_value = ui.password.get()

    run_automation(page, username_value, password_value)

    page.pause()

ui.btn_XuatHoaDon.config(command=start_run)

ui.giaoDien.mainloop()

