
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class profilePage:

    PROFILE_BUTTON = (
        By.XPATH,
        '//*[@id="root"]/div/div[2]/header/div[3]/div[1]'
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def is_profile_button_displayed(self):
        button = self.wait.until(
            EC.visibility_of_element_located(self.PROFILE_BUTTON)
        )
        return button.is_displayed()

    def is_profile_button_enabled(self):
        button = self.wait.until(
            EC.visibility_of_element_located(self.PROFILE_BUTTON)
        )
        return button.is_enabled()

    def click_profile_button(self):
        button = self.wait.until(
            EC.element_to_be_clickable(self.PROFILE_BUTTON)
        )

        button.click()
        time.sleep(2)

        print("Profile icon clicked.")
        print("Current URL:", self.driver.current_url)

    def take_profile_screenshot(self):
        self.driver.save_screenshot("profile_after_click.png")
        print("Screenshot saved.")
