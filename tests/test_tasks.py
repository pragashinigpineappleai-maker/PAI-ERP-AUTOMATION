
import time
from selenium import webdriver

from pages.login_page import LoginPage
from pages.tasks_page import TaskPage


# Login credentials
EMPLOYEE_ID = "PAI099"
PASSWORD = "Humaiz#1234"

LOGIN_URL = "https://pai-erp-qa.pineappleai.cloud/Login"
TASK_URL = "https://pai-erp-qa.pineappleai.cloud/tasks"


# TEST 1: Check My Tasks page navigation
def test_tasks_page():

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

        # Step 3: Create Task page object
        task = TaskPage(driver)

        # Step 4: Check My Tasks button
        print(
            "My Tasks button displayed:",
            task.is_task_button_displayed()
        )

        print(
            "My Tasks button enabled:",
            task.is_task_button_enabled()
        )

        # Step 5: Click My Tasks button
        task.click_task_button()

        time.sleep(3)

        # Step 6: Verify My Tasks page
        assert task.is_task_page_opened(), \
            "My Tasks page did not open!"

        print("Current URL:", driver.current_url)
        print("Page Title:", driver.title)

        # Step 7: Save screenshot
        driver.save_screenshot("tasks_page_result.png")

        print("My Tasks page navigation completed!")

    finally:

        input("Press Enter to close the browser...")

        driver.quit()
