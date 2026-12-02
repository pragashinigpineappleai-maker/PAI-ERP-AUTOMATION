
import time
from selenium import webdriver

from selenium.webdriver.support.ui import WebDriverWait

from pages.login_page import LoginPage
from pages.notification_page import NotificationPage


# Login credentials
EMPLOYEE_ID = "PAI099"
PASSWORD = "Humaiz#1234"

LOGIN_URL = "https://pai-erp-qa.pineappleai.cloud/Login"


# TEST 1: Check Notification button functionality
def test_notification_page():

    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        # Step 1: Open Login page
        driver.get(LOGIN_URL)

        # Step 2: Login
        login = LoginPage(driver)

        login.enter_employee_id(EMPLOYEE_ID)
        login.enter_password(PASSWORD)
        login.click_login()

        # Wait for Dashboard
        WebDriverWait(driver, 20).until(
            lambda d: "employee-dashboard" in d.current_url.lower()
        )

        print("Login successful!")

        # Step 3: Create Notification page object
        notification = NotificationPage(driver)

        # Step 4: Check Notification button
        assert notification.is_notification_button_displayed()
        print("Notification button displayed: True")

        assert notification.is_notification_button_enabled()
        print("Notification button enabled: True")

        # Step 5: Click Notification icon
        notification.click_notification_button()

        time.sleep(2)

        # Step 6: Save screenshot and inspect result
        notification.check_notification_content()

        print("Notification button test completed!")

    finally:
        driver.quit()
