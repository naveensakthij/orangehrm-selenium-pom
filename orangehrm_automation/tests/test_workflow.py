from selenium import webdriver
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.pim_page import PIMPage
from pages.employee_list_page import EmployeeListPage
import time

driver = webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.maximize_window()
time.sleep(2)

# Login
login = LoginPage(driver)
login.login("Admin", "admin123")
time.sleep(3)

# Navigate to PIM
dashboard = DashboardPage(driver)
dashboard.navigate_to_pim()
time.sleep(2)

# Add Employees
pim = PIMPage(driver)
employees = [("John", "Doe"), ("Alice", "Smith"), ("Bob", "Brown")]
for first, last in employees:
    pim.add_employee(first, last)
    time.sleep(2)

# Verify Employees
elist = EmployeeListPage(driver)
for first, last in employees:
    name = f"{first} {last}"
    elist.verify_employee(name)
    time.sleep(1)

# Logout
dashboard.logout()
time.sleep(2)
driver.quit()
