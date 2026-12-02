
import time
from selenium import webdriver
from pages.login_page import LoginPage

def test_login_and_logout():

    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        driver.get("https://pai-erp-qa.pineappleai.cloud/Login")

        login = LoginPage(driver)

        login.enter_employee_id("PAI099")
        login.enter_password("Humaiz#1234")
        login.click_login()

        time.sleep(10)
        print("URL after login:", driver.current_url)

        #assert checks the dashboard url apperas
        assert "/employee-dashboard" in driver.current_url, "Dashboard did not open after login"

        print("Dashboard opened successfully!")

        print("Current URL:", driver.current_url)
        print("Page Title:", driver.title)

        driver.save_screenshot("login_result.png")

    finally:
        driver.quit()
