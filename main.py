import threading
from automation import run_automation
import ui
import config
from multi_browser import run_multi_browser
from excel_reader import read_excel

cfg = config.load_config()

ui.username.insert(0, cfg.get("username", ""))
ui.password.insert(0, cfg.get("password", ""))
ui.donvi.insert(0, cfg.get("donvi", ""))
ui.threads.insert(0, cfg.get("threads", ""))
ui.scale.insert(0, cfg.get("scale", ""))

def start_run():
    def runner():
        total_threads = int(ui.threads.get() or 1)

        username = ui.username.get()
        excel_file = ui.excelPath.get()
        data = read_excel(excel_file)
        password = ui.password.get()
        donvi = ui.donvi.get()
        scale = ui.scale.get()

        config.save_config(username, password, donvi, total_threads, scale)

        run_multi_browser(
            total_threads,
            run_automation,
            username,
            password,
            donvi,
            scale
        )

    threading.Thread(target=runner, daemon=True).start()


ui.btn_Nhap_TNDS.config(command=start_run)

ui.giaoDien.mainloop()