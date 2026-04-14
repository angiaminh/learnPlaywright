def run_automation(page, username, password, donvi):
    login(page, username, password, donvi)
    declare(page)

def login(page, username, password, donvi):
    page.goto("https://portal.pti.com.vn/")

    page.locator('#EMAIL').fill(username)
    page.locator('#EMAIL').press('Enter')

    try:
        page.locator("#DNS").wait_for(timeout=5000)
        page.locator("#DNS").select_option(value=donvi)
    except:
        print("Lỗi: kiểm tra email")

    page.locator('#pas').fill(password)
    page.locator('#DIV_LOGIN button[type="submit"]').click()

    page.get_by_role('link', name='Cấp đơn').wait_for()

def declare(page):
    page.goto('https://portal.pti.com.vn/ContractCar/Certificate?p_type=XLDT')
    page.locator(".fa").first.click()
    # page.get_by_role('textbox', name = 'Nhập mã tìm kiếm ').fill(KenhKhaiThac_value)
    
    
