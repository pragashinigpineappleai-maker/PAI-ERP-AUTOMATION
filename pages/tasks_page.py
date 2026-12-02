
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class TaskPage:

    # My Tasks menu XPath
    TASK_BUTTON = (
        By.XPATH,
        '//*[@id="root"]/div/div[1]/nav/a[2]'
    )

    # Replace with the actual My Tasks URL after checking it
    TASK_URL = "https://pai-erp-qa.pineappleai.cloud/tasks"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    # Check My Tasks button is displayed
    def is_task_button_displayed(self):
        task_button = self.wait.until(
            EC.visibility_of_element_located(self.TASK_BUTTON)
        )
        return task_button.is_displayed()

    # Check My Tasks button is enabled
    def is_task_button_enabled(self):
        task_button = self.wait.until(
            EC.visibility_of_element_located(self.TASK_BUTTON)
        )
        return task_button.is_enabled()

    # Click My Tasks button
    def click_task_button(self):

        task_button = self.wait.until(
            EC.element_to_be_clickable(self.TASK_BUTTON)
        )

        print("My Tasks link text:", task_button.text)
        print("My Tasks link href:", task_button.get_attribute("href"))
        print("My Tasks link displayed:", task_button.is_displayed())
        print("My Tasks link enabled:", task_button.is_enabled())

        task_button.click()

        print("My Tasks link clicked!")
        print("URL after click:", self.driver.current_url)

    # Verify My Tasks page navigation
    def is_task_page_opened(self):

        try:
            self.wait.until(
                EC.url_to_be(self.TASK_URL)
            )

            print("My Tasks page opened successfully!")
            return True

        except TimeoutException:
            print("My Tasks page did not open.")
            print("Current URL:", self.driver.current_url)
            return False
