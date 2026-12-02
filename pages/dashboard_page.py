
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class DashboardPage:

    def __init__(self, driver):
        self.driver = driver

    # Dashboard Sign In button
    SIGN_IN_BUTTON = (
        By.XPATH,
        '//*[@id="root"]/div/div[2]/div/div/div/div[2]/button[2]'
    )

    SIGN_OUT_BUTTON =(
        By.XPATH,
        '//*[@id="root"]/div/div[2]/div/div/div/div[2]/button[2]'
    )

    # Dashboard Take a Break button
    TAKE_BREAK_BUTTON = (
        By.XPATH,
        '//*[@id="root"]/div/div[2]/div/div/div/div[2]/button[1]'
    )
    CONFIRM_SIGN_OUT_YES = (
        By.XPATH,
        "/html/body/div[2]/div/button[1]"
    )
    CONFIRM_SIGN_OUT_NO = (
        By.XPATH,
"/html/body/div[2]/div/button[2]"    )

    def is_sign_in_button_displayed(self):
        return self.driver.find_element(
            *self.SIGN_IN_BUTTON
        ).is_displayed()

    def is_sign_in_button_enabled(self):
        return self.driver.find_element(
            *self.SIGN_IN_BUTTON
        ).is_enabled()
#check wherather that sign in is working
    def click_sign_in_button(self):
        self.driver.find_element(
            *self.SIGN_IN_BUTTON
        ).click()

    def is_sign_out_button_displayed(self):
        return self.driver.find_element(
            *self.SIGN_OUT_BUTTON
        ).is_displayed()

    def is_sign_out_button_enabled(self):
        return self.driver.find_element(
            *self.SIGN_OUT_BUTTON
        ).is_enabled()

    def click_sign_out_button(self):
        self.driver.find_element(
            *self.SIGN_OUT_BUTTON
        ).click()

    def confirm_sign_out(self):
        yes_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.CONFIRM_SIGN_OUT_YES)
        )
        yes_button.click()

    def cancel_sign_out(self):
            no_button = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable(self.CONFIRM_SIGN_OUT_NO)
            )
            no_button.click()

    def is_take_break_button_displayed(self):
        return self.driver.find_element(
            *self.TAKE_BREAK_BUTTON
        ).is_displayed()

    def is_take_break_button_enabled(self):
        return self.driver.find_element(
            *self.TAKE_BREAK_BUTTON
        ).is_enabled()

    def click_take_break_button(self):
        self.driver.find_element(
            *self.TAKE_BREAK_BUTTON
        ).click()