
import time

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


# Test credentials
EMPLOYEE_ID = "PAI099"
PASSWORD = "Humaiz#1234"

LOGIN_URL = "https://pai-erp-qa.pineappleai.cloud/Login"


# Common function: Login and open Dashboard
def login_to_dashboard(driver):

    driver.get(LOGIN_URL)

    login = LoginPage(driver)

    login.enter_employee_id(EMPLOYEE_ID)
    login.enter_password(PASSWORD)
    login.click_login()

    # Wait until Dashboard loads
    WebDriverWait(driver, 20).until(
        EC.url_contains("employee-dashboard")
    )

    print("Login successful!")
    print("Current URL:", driver.current_url)
    print("Page Title:", driver.title)

    return DashboardPage(driver)


# TEST 1: Check Dashboard Sign In button
def test_dashboard_sign_in_button():

    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        dashboard = login_to_dashboard(driver)

        # Wait until Sign In button is clickable
        WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable(dashboard.SIGN_IN_BUTTON)
        )

        print("Sign In button displayed:",
              dashboard.is_sign_in_button_displayed())

        print("Sign In button enabled:",
              dashboard.is_sign_in_button_enabled())

        assert dashboard.is_sign_in_button_displayed()
        assert dashboard.is_sign_in_button_enabled()

        # Click Sign In
        dashboard.click_sign_in_button()

        time.sleep(3)

        print("Sign In action completed!")

        print("Take a Break enabled:",
              dashboard.is_take_break_button_enabled())

        print("Sign Out button displayed:",
              dashboard.is_sign_out_button_displayed())

        print("Sign Out button enabled:",
              dashboard.is_sign_out_button_enabled())

    finally:
        driver.quit()


# TEST 2: Check Sign Out confirmation - No button
def test_sign_out_confirm_no():

    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        dashboard = login_to_dashboard(driver)

        # Sign in before testing Sign Out
        dashboard.click_sign_in_button()
        time.sleep(3)

        # Click Sign Out
        dashboard.click_sign_out_button()
        time.sleep(2)

        # Select No / Cancel
        dashboard.cancel_sign_out()
        time.sleep(2)

        print("Sign Out cancelled successfully!")

        print("Sign Out button displayed:",
              dashboard.is_sign_out_button_displayed())

        assert dashboard.is_sign_out_button_displayed()

    finally:
        driver.quit()


# TEST 3: Check Take a Break button
def test_take_a_break():

    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        dashboard = login_to_dashboard(driver)

        # Sign in before taking a break
        dashboard.click_sign_in_button()
        time.sleep(3)

        print("Take a Break displayed:",
              dashboard.is_take_break_button_displayed())

        print("Take a Break enabled:",
              dashboard.is_take_break_button_enabled())

        assert dashboard.is_take_break_button_displayed()
        assert dashboard.is_take_break_button_enabled()

        # Click Take a Break
        dashboard.click_take_break_button()

        time.sleep(3)

        driver.save_screenshot("take_a_break_result.png")

        print("Take a Break button clicked successfully!")

    finally:
        driver.quit()
