from utilities.config_reader import read_config
from pages.login_page import LoginPage

def test_login_successful(driver):
    base_url = read_config("DEFAULT", "base_url")
    username = read_config("USER_STANDARD", "username")
    password = read_config("USER_STANDARD", "password")

    login_page = LoginPage(driver)
    login_page.open(base_url)
    login_page.login(username, password)

    # Verify login
    assert "inventory" in driver.current_url
    assert login_page.verify_logo_displayed()
