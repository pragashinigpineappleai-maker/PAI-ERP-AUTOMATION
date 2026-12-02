#imports the pytest library
import pytest

#imports selenium webdriver,which controls the browser
from selenium import webdriver

#tells the pytest that the following function is a fixture
@pytest.fixture

#create a fixture named driver
def driver():

    # Step 1: Open Chrome browser
    driver = webdriver.Chrome()

    # Step 2: Maximize browser
    driver.maximize_window()

    # Step 3: Provide browser to test
    yield driver

    # Step 4: Close browser
    driver.quit()
