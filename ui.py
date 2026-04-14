from tkinter import Tk
from tkinter import ttk

giaoDien = Tk()
label_width = 12
giaoDien.geometry('700x600')

ttk.Label(giaoDien, text='Username', width=label_width).grid(row=0, column=0)
username = ttk.Entry(giaoDien, width=50)
username.grid(row=0, column=1)

ttk.Label(giaoDien, text='Password', width=label_width).grid(row=1, column=0)
password = ttk.Entry(giaoDien, width=50, show='*')
password.grid(row=1, column=1)

functionFrame = ttk.Frame(giaoDien)
functionFrame.grid(row=7, column=0, sticky='ew')

btn_XuatHoaDon = ttk.Button(functionFrame, text='Xuất Hóa Đơn', width=30)
btn_XuatHoaDon.grid(row=0,column=0)


