
import time
from selenium import webdriver

from pages.login_page import LoginPage
from pages.leave_page import LeavePage


# Login credentials
EMPLOYEE_ID = "PAI099"
PASSWORD = "Humaiz#1234"

LOGIN_URL = "https://pai-erp-qa.pineappleai.cloud/Login"
LEAVE_URL = "https://pai-erp-qa.pineappleai.cloud/leaves"


# TEST 1: Check Leave page navigation
def test_leave_page():

    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        # Step 1: Open login page
        driver.get(LOGIN_URL)

        # Step 2: Login
        login = LoginPage(driver)
        login.enter_employee_id(EMPLOYEE_ID)
        login.enter_password(PASSWORD)
        login.click_login()

        # Wait for dashboard to load
        time.sleep(5)

        # Step 3: Create Leave page object
        leave = LeavePage(driver)

        # Step 4: Check Leave button
        print(
            "Leave button displayed:",
            leave.is_leave_button_displayed()
        )

        print(
            "Leave button enabled:",
            leave.is_leave_button_enabled()
        )

        # Step 5: Click Leave button
        leave.click_leave_button()

        # Step 6: Verify Leave page
        assert leave.is_leave_page_opened(), \
            "Leave page did not open!"

        print("Current URL:", driver.current_url)
        print("Page Title:", driver.title)

        # Step 7: Save screenshot
        driver.save_screenshot("leave_page_result.png")

        print("Leave page navigation completed!")


    finally:

        input("Press Enter to close the browser...")

        driver.quit()