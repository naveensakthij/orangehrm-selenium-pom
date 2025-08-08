from selenium.webdriver.common.by import By
import time

class EmployeeListPage:
    def __init__(self, driver):
        self.driver = driver
        self.employee_list_tab = (By.LINK_TEXT, "Employee List")
        self.rows = (By.XPATH, "//div[@class='oxd-table-card']")

    def verify_employee(self, name):
        self.driver.find_element(*self.employee_list_tab).click()
        time.sleep(2)
        elements = self.driver.find_elements(*self.rows)
        for row in elements:
            if name in row.text:
                print(f"Name Verified: {name}")
                return True
        print(f"Name NOT found: {name}")
        return False
