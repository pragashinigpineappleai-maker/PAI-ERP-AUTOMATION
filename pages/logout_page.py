
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class LogoutPage:

    # Logout menu XPath
    LOGOUT_BUTTON = (
        By.XPATH,
        '//*[@id="root"]/div/div[1]/nav/a[5]'
    )

    # Login page Employee ID field
    EMPLOYEE_ID_FIELD = (
        By.XPATH,
        '//*[@id="root"]/div/div/div/div/div/div/div[2]/div/div[2]/div/input'
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    # Check Logout button is displayed
    def is_logout_button_displayed(self):

        button = self.wait.until(
            EC.visibility_of_element_located(self.LOGOUT_BUTTON)
        )

        return button.is_displayed()

    # Check Logout button is enabled
    def is_logout_button_enabled(self):

        button = self.wait.until(
            EC.visibility_of_element_located(self.LOGOUT_BUTTON)
        )

        return button.is_enabled()

    # Click Logout button
    def click_logout_button(self):

        button = self.wait.until(
            EC.element_to_be_clickable(self.LOGOUT_BUTTON)
        )

        print("Logout button text:", button.text)
        print("Logout button href:", button.get_attribute("href"))

        button.click()

        print("Logout button clicked!")
        print("URL after click:", self.driver.current_url)

    # Verify that Logout returns to Login page

    def is_logout_page_opened(self):
        import time

        time.sleep(3)

        print("Current URL:", self.driver.current_url)
        print("Page Title:", self.driver.title)

        print(
            "Employee ID field found:",
            len(self.driver.find_elements(*self.EMPLOYEE_ID_FIELD)) > 0
        )

        self.driver.save_screenshot("logout_debug.png")

        return len(
            self.driver.find_elements(*self.EMPLOYEE_ID_FIELD)
        ) > 0
