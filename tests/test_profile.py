
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.profile_page import profilePage


def test_profile_button(driver):

    # Step 1: Open login page
    driver.get("https://pai-erp-qa.pineappleai.cloud/Login")

    # Step 2: Login
    login = LoginPage(driver)

    login.enter_employee_id("PAI099")
    login.enter_password("YOUR_PASSWORD")
    login.click_login()

    # Step 3: Wait for dashboard
    WebDriverWait(driver, 30).until(
        EC.url_contains("employee-dashboard")
    )

    print("Login successful!")

    # Step 4: Create profile object
    profile = profilePage(driver)

    # Step 5: Check profile icon
    assert profile.is_profile_button_displayed()
    print("Profile button displayed: True")

    assert profile.is_profile_button_enabled()
    print("Profile button enabled: True")

    # Step 6: Click profile icon
    old_url = driver.current_url

    profile.click_profile_button()

    # Step 7: Save screenshot
    profile.take_profile_screenshot()

    # Step 8: Display navigation result
    new_url = driver.current_url

    print("URL before click:", old_url)
    print("URL after click:", new_url)

    if new_url != old_url:
        print("Profile navigation detected.")
    else:
        print("URL did not change after clicking Profile.")
