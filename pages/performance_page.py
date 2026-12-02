
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class PERFORMANCEPage:

    # My PERFORMANCEs menu XPath
    PERFORMANCE_BUTTON = (
        By.XPATH,
        '//*[@id="root"]/div/div[1]/nav/a[4]'
    )

    # Replace with the actual My PERFORMANCEs URL after checking it
    PERFORMANCE_URL = "https://pai-erp-qa.pineappleai.cloud/performance"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    # Check My PERFORMANCEs button is displayed
    def is_PERFORMANCE_button_displayed(self):
        PERFORMANCE_button = self.wait.until(
            EC.visibility_of_element_located(self.PERFORMANCE_BUTTON)
        )
        return PERFORMANCE_button.is_displayed()

    # Check My PERFORMANCEs button is enabled
    def is_PERFORMANCE_button_enabled(self):
        PERFORMANCE_button = self.wait.until(
            EC.visibility_of_element_located(self.PERFORMANCE_BUTTON)
        )
        return PERFORMANCE_button.is_enabled()

    # Click My PERFORMANCEs button
    def click_PERFORMANCE_button(self):

        PERFORMANCE_button = self.wait.until(
            EC.element_to_be_clickable(self.PERFORMANCE_BUTTON)
        )

        print("My PERFORMANCEs link text:", PERFORMANCE_button.text)
        print("My PERFORMANCEs link href:", PERFORMANCE_button.get_attribute("href"))
        print("My PERFORMANCEs link displayed:", PERFORMANCE_button.is_displayed())
        print("My PERFORMANCEs link enabled:", PERFORMANCE_button.is_enabled())

        PERFORMANCE_button.click()

        print("My PERFORMANCEs link clicked!")
        print("URL after click:", self.driver.current_url)

    # Verify My PERFORMANCEs page navigation
    def is_PERFORMANCE_page_opened(self):

        try:
            self.wait.until(
                EC.url_to_be(self.PERFORMANCE_URL)
            )

            print("My PERFORMANCEs page opened successfully!")
            return True

        except TimeoutException:
            print("My PERFORMANCEs page did not open.")
            print("Current URL:", self.driver.current_url)
            return False
