#from – Tells Python where to get something
#selenium – Our browser automation library
#webdriver – Controls the browser
#By – Helps Selenium identify elements on a webpage


from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:

    def __init__(self, driver):
        self.driver = driver

    EMPLOYEE_ID = (By.XPATH, '//*[@id="root"]/div/div/div/div/div/div/div[2]/div/div[2]/div/input')

    PASSWORD = (By.XPATH, '//*[@id="root"]/div/div/div/div/div/div/div[2]/div/div[3]/div/input')

    LOGIN_BUTTON = (By.XPATH, '//*[@id="root"]/div/div/div/div/div/div/div[2]/div/button')

    def enter_employee_id(self, employee_id):
        self.driver.find_element(*self.EMPLOYEE_ID).send_keys(employee_id)

    def enter_password(self, password):
        self.driver.find_element(*self.PASSWORD).send_keys(password)

    def click_login(self):
        button = self.driver.find_element(*self.LOGIN_BUTTON)

        print("Button displayed:", button.is_displayed())
        print("Button enabled:", button.is_enabled())

        if button.is_enabled():
            button.click()
        else:
            print("Login button is disabled!")
        button.click()

        self.driver.save_screenshot("login_debug.png")

        self.driver.save_screenshot("login_debug.png")
