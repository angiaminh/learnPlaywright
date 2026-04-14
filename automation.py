import tkinter.messagebox as msg

def run_automation(page, username_value, password_value):
    login(page, username_value, password_value)


def login(page, username_value, password_value):
    page.goto("https://portal.pti.com.vn/")

    input_Email = page.locator('#EMAIL')
    input_Email.fill(username_value)
    input_Email.press('Enter')
    try:
        page.locator("#DNS").wait_for(5000)
    except Exception as e:
        msg.showerror("Lỗi", str(e))

    page.locator("#DNS").wait_for()
    page.locator("#DNS").select_option(value="045")

    page.locator('#pas').fill(password_value)
    page.locator('#DIV_LOGIN button[type="submit"]').click()
    
