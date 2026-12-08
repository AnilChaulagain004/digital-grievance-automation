from selenium.webdriver.common.by import By
from pages.login_page import LoginPage


VALID_EMAIL = "anilreg001@gmail.com"
VALID_PASSWORD = "Test@1234"

INVALID_PASSWORD = "Wrong@1234"
UNREGISTERED_EMAIL = "unknownuser001@gmail.com"


def open_login(driver):
    login_page = LoginPage(driver)
    login_page.open()
    return login_page


# ============================================================
# LOGIN-001 - Login Page Access
# ============================================================

def test_login_001_login_page_access(driver):
    login_page = open_login(driver)

    assert "/login/" in driver.current_url


# ============================================================
# LOGIN-002 - Login Page UI
# ============================================================

def test_login_002_login_page_ui(driver):
    login_page = open_login(driver)

    assert login_page.email_field().is_displayed()
    assert login_page.password_field().is_displayed()
    assert login_page.sign_in_button().is_displayed()
    assert login_page.remember_me().is_displayed()
    assert login_page.forgot_password_link().is_displayed()
    assert login_page.create_account_link().is_displayed()


# ============================================================
# LOGIN-003 - Valid Login
# ============================================================

def test_login_003_valid_login(driver):
    login_page = open_login(driver)

    login_page.enter_email(VALID_EMAIL)
    login_page.enter_password(VALID_PASSWORD)
    login_page.click_sign_in()

    assert "/profile/" in driver.current_url


# ============================================================
# LOGIN-004 - Empty Email
# ============================================================

def test_login_004_empty_email(driver):
    login_page = open_login(driver)

    login_page.enter_password(VALID_PASSWORD)
    login_page.click_sign_in()

    assert login_page.email_error() != ""
    assert "/profile/" not in driver.current_url


# ============================================================
# LOGIN-005 - Empty Password
# ============================================================

def test_login_005_empty_password(driver):
    login_page = open_login(driver)

    login_page.enter_email(VALID_EMAIL)
    login_page.click_sign_in()

    assert login_page.password_error() != ""
    assert "/profile/" not in driver.current_url


# ============================================================
# LOGIN-006 - Both Fields Empty
# ============================================================

def test_login_006_both_fields_empty(driver):
    login_page = open_login(driver)

    login_page.click_sign_in()

    assert login_page.email_error() != ""
    assert login_page.password_error() != ""
    assert "/profile/" not in driver.current_url


# ============================================================
# LOGIN-007 - Invalid Password
# ============================================================

def test_login_007_invalid_password(driver):
    login_page = open_login(driver)

    login_page.enter_email(VALID_EMAIL)
    login_page.enter_password(INVALID_PASSWORD)
    login_page.click_sign_in()

    assert "/profile/" not in driver.current_url
    assert login_page.login_error() != ""


# ============================================================
# LOGIN-008 - Unregistered Email
# ============================================================

def test_login_008_unregistered_email(driver):
    login_page = open_login(driver)

    login_page.enter_email(UNREGISTERED_EMAIL)
    login_page.enter_password(VALID_PASSWORD)
    login_page.click_sign_in()

    assert "/profile/" not in driver.current_url
    assert login_page.login_error() != ""


# ============================================================
# LOGIN-009 - Password Is Masked
# ============================================================

def test_login_009_password_is_masked(driver):
    login_page = open_login(driver)

    login_page.enter_password(VALID_PASSWORD)

    password_type = login_page.password_field().get_attribute("type")

    assert password_type == "password"


# ============================================================
# LOGIN-010 - Password Show/Hide
# ============================================================

def test_login_010_password_show_hide(driver):
    login_page = open_login(driver)

    login_page.enter_password(VALID_PASSWORD)

    assert login_page.password_field().get_attribute("type") == "password"

    login_page.click_password_visibility()

    assert login_page.password_field().get_attribute("type") == "text"

    login_page.click_password_visibility()

    assert login_page.password_field().get_attribute("type") == "password"


# ============================================================
# LOGIN-011 - Remember Me
# ============================================================

def test_login_011_remember_me(driver):
    login_page = open_login(driver)

    remember_checkbox = login_page.remember_me()

    assert remember_checkbox.is_displayed()
    assert remember_checkbox.is_enabled()

    if not remember_checkbox.is_selected():
        login_page.click_remember_me()

    assert remember_checkbox.is_selected()


# ============================================================
# LOGIN-013 - Forgot Password
# ============================================================

def test_login_013_forgot_password(driver):
    login_page = open_login(driver)

    login_page.click_forgot_password()

    assert "/forgot-password/" in driver.current_url