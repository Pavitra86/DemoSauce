from utilities.config_reader import read_config
from pages.login_page import LoginPage

def test_login_failed(driver):
    base_url = read_config("DEFAULT", "base_url")
    username = read_config("USER_LOCKED", "username")
    password = read_config("USER_LOCKED", "password")

    login_page = LoginPage(driver)
    login_page.open(base_url)
    login_page.login(username, password)

    error_text = login_page.get_error_message()
    assert "Sorry, this user has been locked out" in error_text
