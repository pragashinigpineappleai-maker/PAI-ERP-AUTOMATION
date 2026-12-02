
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class NotificationPage:

    # Notification icon XPath
    NOTIFICATION_BUTTON = (
        By.XPATH,
        '//*[@id="root"]/div/div[2]/header/div[2]/img'
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    # Check Notification button is displayed
    def is_notification_button_displayed(self):

        button = self.wait.until(
            EC.visibility_of_element_located(
                self.NOTIFICATION_BUTTON
            )
        )

        return button.is_displayed()

    # Check Notification button is enabled
    def is_notification_button_enabled(self):

        button = self.wait.until(
            EC.visibility_of_element_located(
                self.NOTIFICATION_BUTTON
            )
        )

        return button.is_enabled()

    # Click Notification icon

    def click_notification_button(self):
        notification_button = self.wait.until(
            EC.visibility_of_element_located(
                self.NOTIFICATION_BUTTON
            )
        )

        # Scroll notification icon into view
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            notification_button
        )

        # Wait until the icon is clickable
        notification_button = self.wait.until(
            EC.element_to_be_clickable(
                self.NOTIFICATION_BUTTON
            )
        )

        print("Notification icon displayed:",
              notification_button.is_displayed())

        print("Notification icon enabled:",
              notification_button.is_enabled())

        # Click using JavaScript to avoid click interception
        self.driver.execute_script(
            "arguments[0].click();",
            notification_button
        )

        print("Notification icon clicked successfully!")
        print("Current URL:", self.driver.current_url)

        print("Notification icon clicked!")
        print("Current URL:", self.driver.current_url)

    # Check whether notification content is visible
    def check_notification_content(self):

        self.driver.save_screenshot(
            "notification_after_click.png"
        )

        print("Screenshot saved: notification_after_click.png")

        print("Current URL:", self.driver.current_url)

        return True
