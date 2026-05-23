from time import sleep

from pages.login_page import LoginPage
from config.env import ConfigReader

def test_login_page(setup_and_teardown):
    driver = setup_and_teardown
    login = LoginPage(driver)

    # reading data from config file
    config = ConfigReader.read_config()
    env = config['qa']

    USER_EMAIL = env['user_email']
    USER_PASSWORD = env['password']

    login.click_login()
    login.click_google()
    login.switch_to_latest_window()
    login.enter_text_gmail(USER_EMAIL)
    login.click_next()
    sleep(3)
    login.enter_text_passwd(USER_PASSWORD)
    login.click_passwd_next()

    assert driver.current_url is not None