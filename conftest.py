import os
import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import configparser

# Read config file
config = configparser.ConfigParser()
config.read("config.ini")

@pytest.fixture(scope="session")
def read_config():
    """Read configuration from config.ini"""
    return config

@pytest.fixture(scope="function")
def driver():

    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")

    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    }
    chrome_options.add_experimental_option("prefs", prefs)

    chrome_options.add_argument("--log-level=3")
    chrome_options.add_experimental_option('excludeSwitches', ['enable-logging'])

    # Set up ChromeDriver automatically
    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    yield driver
    driver.quit()


# ✅ Take screenshots for BOTH passed and failed tests
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook that runs after each test step"""
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call":
        driver = item.funcargs.get("driver", None)
        if driver:

            timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
            screenshot_name = f"{item.name}_{timestamp}.png"
            screenshot_path = os.path.join(os.getcwd(), "screenshots", screenshot_name)


            os.makedirs(os.path.dirname(screenshot_path), exist_ok=True)
            driver.save_screenshot(screenshot_path)

            if rep.failed:
                print(f"❌ Test FAILED. Screenshot saved at: {screenshot_path}")
            else:
                print(f"✅ Test PASSED. Screenshot saved at: {screenshot_path}")
