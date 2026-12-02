
import time
from selenium import webdriver

from pages.login_page import LoginPage
from pages.logout_page import LogoutPage


# Login credentials
EMPLOYEE_ID = "PAI099"
PASSWORD = "YOUR_PASSWORD"

LOGIN_URL = "https://pai-erp-qa.pineappleai.cloud/Login"


# TEST 1: Check Logout functionality
def test_logout_page():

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
        from selenium.webdriver.support.ui import WebDriverWait

        WebDriverWait(driver, 20).until(
            lambda d: "employee-dashboard" in d.current_url.lower()
        )

        print("Login successful!")
        print("Dashboard URL:", driver.current_url)

        # Step 3: Create Logout page object
        logout = LogoutPage(driver)

        # Step 4: Check Logout button
        print(
            "Logout button displayed:",
            logout.is_logout_button_displayed()
        )

        print(
            "Logout button enabled:",
            logout.is_logout_button_enabled()
        )

        # Step 5: Click Logout
        logout.click_logout_button()

        time.sleep(2)

        # Step 6: Verify Login page appears
        assert logout.is_logout_page_opened(), \
            "Logout failed! Login page did not appear."

        # Step 7: Print result
        print("Current URL:", driver.current_url)
        print("Page Title:", driver.title)

        # Step 8: Save screenshot
        driver.save_screenshot("logout_page_result.png")

        print("Logout testing completed successfully!")


    finally:

        driver.save_screenshot("logout_failure.png")

        print("Final URL:", driver.current_url)

        print("Final Page Title:", driver.title)

        driver.quit()

        logout.click_logout_button()
        print("Logout button click completed!")
        print("URL after logout:", driver.current_url)

        driver.save_screenshot("after_logout_click.png")
