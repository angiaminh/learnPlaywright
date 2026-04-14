from tkinter import Tk
from tkinter import ttk
from tkinter import filedialog

giaoDien = Tk()
giaoDien.title("Nhập Liệu Bảo Hiểm")
giaoDien.geometry('500x480')

style = ttk.Style()
style.configure('.', font=('Segoe UI', 10))
style.configure('Title.TLabel', font=('Segoe UI', 14, 'bold'))

# ===== Title =====
ttk.Label(giaoDien, text='BẢO HIỂM TNDS', style='Title.TLabel').pack(pady=8)

main_frame = ttk.Frame(giaoDien, padding=15)
main_frame.pack(fill='both', expand=True)

# ===== Thông tin tài khoản =====
account_frame = ttk.LabelFrame(main_frame, text="Thông tin tài khoản", padding=10)
account_frame.pack(fill='x', pady=8)

account_frame.grid_columnconfigure(1, weight=1)

ttk.Label(account_frame, text='Username').grid(row=0, column=0, sticky='w', pady=5)
username = ttk.Entry(account_frame)
username.grid(row=0, column=1, sticky='ew', padx=5, pady=5)

ttk.Label(account_frame, text='Password').grid(row=1, column=0, sticky='w', pady=5)
password = ttk.Entry(account_frame, show='*')
password.grid(row=1, column=1, sticky='ew', padx=5, pady=5)

ttk.Label(account_frame, text='Đơn vị').grid(row=2, column=0, sticky='w', pady=5)
donvi = ttk.Entry(account_frame)
donvi.grid(row=2, column=1, sticky='ew', padx=5, pady=5)

# ===== Excel =====
excel_frame = ttk.LabelFrame(main_frame, text="Dữ liệu đầu vào", padding=10)
excel_frame.pack(fill='x', pady=8)

excel_frame.grid_columnconfigure(1, weight=1)

ttk.Label(excel_frame, text='File Excel').grid(row=0, column=0, sticky='w')
excelPath = ttk.Entry(excel_frame)
excelPath.grid(row=0, column=1, sticky='ew', padx=5)

def choose_file():
    file = filedialog.askopenfilename(filetypes=[("Excel files", "*.xlsx *.xls")])
    if file:
        excelPath.delete(0, 'end')
        excelPath.insert(0, file)

ttk.Button(excel_frame, text='Chọn file', command=choose_file)

# ===== Config =====
config_frame = ttk.LabelFrame(main_frame, text="Cấu hình chạy", padding=10)
config_frame.pack(fill='x', pady=8)

config_frame.grid_columnconfigure(1, weight=1)
config_frame.grid_columnconfigure(3, weight=1)

ttk.Label(config_frame, text='Threads').grid(row=0, column=0, sticky='w')
threads = ttk.Entry(config_frame)
threads.grid(row=0, column=1, sticky='ew', padx=5)

ttk.Label(config_frame, text='Scale').grid(row=0, column=2, sticky='w')
scale = ttk.Entry(config_frame)
scale.grid(row=0, column=3, sticky='ew', padx=5)

# ===== Button =====
btn_frame = ttk.Frame(main_frame)
btn_frame.pack(fill='x', pady=10)

btn_Nhap_TNDS = ttk.Button(btn_frame, text='Nhập TNDS')
btn_Nhap_TNDS.pack(fill='x', ipady=6)
