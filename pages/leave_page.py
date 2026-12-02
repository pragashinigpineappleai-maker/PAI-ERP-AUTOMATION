
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class LeavePage:

    # Corrected Leave menu XPath
    LEAVE_BUTTON = (
        By.XPATH,
        '//*[@id="root"]/div/div[1]/nav/a[3]'
    )

    LEAVE_URL = "https://pai-erp-qa.pineappleai.cloud/leaves"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    # Check Leave button is displayed
    def is_leave_button_displayed(self):
        leave_button = self.wait.until(
            EC.visibility_of_element_located(self.LEAVE_BUTTON)
        )
        return leave_button.is_displayed()

    # Check Leave button is enabled
    def is_leave_button_enabled(self):
        leave_button = self.wait.until(
            EC.visibility_of_element_located(self.LEAVE_BUTTON)
        )
        return leave_button.is_enabled()

    # Click Leave button
    def click_leave_button(self):

        leave_button = self.wait.until(
            EC.element_to_be_clickable(self.LEAVE_BUTTON)
        )

        print("Leave link text:", leave_button.text)
        print("Leave link href:", leave_button.get_attribute("href"))
        print("Leave link displayed:", leave_button.is_displayed())
        print("Leave link enabled:", leave_button.is_enabled())

        leave_button.click()

        print("Leave link clicked!")
        print("URL after click:", self.driver.current_url)

    # Verify Leave page navigation
    def is_leave_page_opened(self):

        try:
            self.wait.until(
                EC.url_to_be(self.LEAVE_URL)
            )

            print("Leave page opened successfully!")
            return True

        except TimeoutException:
            print("Leave page did not open.")
            print("Current URL:", self.driver.current_url)
            return False
