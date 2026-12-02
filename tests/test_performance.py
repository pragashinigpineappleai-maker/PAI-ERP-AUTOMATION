
import time
from selenium import webdriver

from pages.login_page import LoginPage
from pages.performance_page import PERFORMANCEPage


# Login credentials
EMPLOYEE_ID = "PAI099"
PASSWORD = "Humaiz#1234"

LOGIN_URL = "https://pai-erp-qa.pineappleai.cloud/Login"
PERFORMANCE_URL = "https://pai-erp-qa.pineappleai.cloud/performance"


# TEST 1: Check My PERFORMANCEs page navigation
def test_PERFORMANCEs_page():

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

        print("Login successful!")
        print("Current URL:", driver.current_url)

        # Step 3: Create PERFORMANCE page object
        PERFORMANCE = PERFORMANCEPage(driver)

        # Step 4: Check My PERFORMANCEs button
        print(
            "My PERFORMANCEs button displayed:",
            PERFORMANCE.is_PERFORMANCE_button_displayed()
        )

        print(
            "My PERFORMANCEs button enabled:",
            PERFORMANCE.is_PERFORMANCE_button_enabled()
        )

        # Step 5: Click My PERFORMANCEs button
        PERFORMANCE.click_PERFORMANCE_button()

        time.sleep(3)

        # Step 6: Verify My PERFORMANCEs page
        assert PERFORMANCE.is_PERFORMANCE_page_opened(), \
            "My PERFORMANCEs page did not open!"

        print("Current URL:", driver.current_url)
        print("Page Title:", driver.title)

        # Step 7: Save screenshot
        driver.save_screenshot("PERFORMANCEs_page_result.png")

        print("My PERFORMANCEs page navigation completed!")

    finally:

        input("Press Enter to close the browser...")

        driver.quit()
