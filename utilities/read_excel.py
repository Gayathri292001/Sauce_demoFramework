import openpyxl

def get_data():
    wb = openpyxl.load_workbook("C://Users//Admin//PycharmProjects//Selenium_E26//Sauce_demo_Framework//excel_data//login_data.xlsx")
    sheet = wb['Data']
    data = []
    for i in sheet.iter_rows(min_row=2, values_only=True):
        data.append(i)
    return data