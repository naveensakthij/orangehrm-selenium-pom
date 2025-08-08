from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains

class DashboardPage:
    def __init__(self, driver):
        self.driver = driver
        self.pim_tab = (By.XPATH, "//span[text()='PIM']")
        self.profile_menu = (By.CLASS_NAME, "oxd-userdropdown-tab")
        self.logout_option = (By.XPATH, "//a[text()='Logout']")

    def navigate_to_pim(self):
        ActionChains(self.driver).move_to_element(self.driver.find_element(*self.pim_tab)).click().perform()

    def logout(self):
        self.driver.find_element(*self.profile_menu).click()
        self.driver.find_element(*self.logout_option).click()
