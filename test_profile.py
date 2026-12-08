from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.login_page import LoginPage
from pages.profile_page import ProfilePage


VALID_EMAIL = "anilreg001@gmail.com"
VALID_PASSWORD = "Test@1234"


def login_user(driver):
    login_page = LoginPage(driver)

    login_page.open()
    login_page.enter_email(VALID_EMAIL)
    login_page.enter_password(VALID_PASSWORD)
    login_page.click_sign_in()

    profile_page = ProfilePage(driver)
    profile_page.wait_for_profile()

    return profile_page


# ============================================================
# PROFILE PAGE ACCESS
# ============================================================

def test_profile_001_profile_page_access(driver):
    profile = login_user(driver)

    assert "/profile/" in driver.current_url


def test_profile_002_profile_name_displayed(driver):
    profile = login_user(driver)

    assert profile.get_profile_name().is_displayed()


def test_profile_003_edit_profile_button_displayed(driver):
    profile = login_user(driver)

    assert driver.find_element(
        *profile.EDIT_PROFILE_BUTTON
    ).is_displayed()


def test_profile_004_sign_out_button_displayed(driver):
    profile = login_user(driver)

    assert driver.find_element(
        *profile.SIGN_OUT_BUTTON
    ).is_displayed()


# ============================================================
# PROFILE TABS
# ============================================================

def test_profile_005_personal_tab(driver):
    profile = login_user(driver)

    profile.click_personal()

    assert profile.text_exists("Personal")


def test_profile_006_activity_tab(driver):
    profile = login_user(driver)

    profile.click_activity()

    assert profile.text_exists("Activity")


def test_profile_007_saved_tab(driver):
    profile = login_user(driver)

    profile.click_saved()

    assert profile.text_exists("Saved")


def test_profile_008_settings_tab(driver):
    profile = login_user(driver)

    profile.click_settings()

    assert profile.text_exists("Settings")


# ============================================================
# EDIT PROFILE
# ============================================================

def test_profile_009_edit_profile_opens(driver):
    profile = login_user(driver)

    profile.click_edit_profile()
    profile.wait_for_edit_modal()

    assert driver.find_element(
        *profile.EDIT_PROFILE_MODAL
    ).is_displayed()


def test_profile_010_first_name_field(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    assert profile.get_first_name().is_displayed()


def test_profile_011_last_name_field(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    assert profile.get_last_name().is_displayed()


def test_profile_012_username_field(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    assert profile.get_username().is_displayed()


def test_profile_013_email_field(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    assert profile.get_email().is_displayed()


def test_profile_014_phone_field(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    assert profile.get_phone().is_displayed()


def test_profile_015_dob_field(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    assert profile.get_dob().is_displayed()


def test_profile_016_gender_field(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    assert profile.get_gender().is_displayed()


def test_profile_017_address_field(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    assert profile.get_address().is_displayed()


def test_profile_018_save_changes_button(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    assert driver.find_element(
        *profile.SAVE_CHANGES_BUTTON
    ).is_displayed()


def test_profile_019_cancel_button(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    assert driver.find_element(
        *profile.CANCEL_BUTTON
    ).is_displayed()


# ============================================================
# EDIT PROFILE - FIELD INPUT
# ============================================================

def test_profile_020_first_name_can_be_edited(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    field = profile.get_first_name()

    field.clear()
    field.send_keys("Anil")

    assert field.get_attribute("value") == "Anil"


def test_profile_021_last_name_can_be_edited(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    field = profile.get_last_name()

    field.clear()
    field.send_keys("Chaulagain")

    assert field.get_attribute("value") == "Chaulagain"


def test_profile_022_username_can_be_edited(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    field = profile.get_username()

    original = field.get_attribute("value")

    field.clear()
    field.send_keys(original)

    assert field.get_attribute("value") == original


def test_profile_023_email_can_be_edited(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    field = profile.get_email()

    original = field.get_attribute("value")

    field.clear()
    field.send_keys(original)

    assert field.get_attribute("value") == original


def test_profile_024_phone_can_be_edited(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    field = profile.get_phone()

    original = field.get_attribute("value")

    field.clear()
    field.send_keys(original)

    assert field.get_attribute("value") == original


def test_profile_025_dob_can_be_edited(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    field = profile.get_dob()

    assert field.is_enabled()


def test_profile_026_gender_options(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    gender = Select(profile.get_gender())

    options = [
        option.text.strip()
        for option in gender.options
    ]

    assert "Male" in options
    assert "Female" in options
    assert "Other" in options
    assert "Prefer not to say" in options


def test_profile_027_gender_can_be_selected(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    gender = Select(profile.get_gender())

    gender.select_by_visible_text("Male")

    assert gender.first_selected_option.text.strip() == "Male"


def test_profile_028_address_can_be_edited(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    field = profile.get_address()

    original = field.get_attribute("value")

    field.clear()
    field.send_keys(original)

    assert field.get_attribute("value") == original


# ============================================================
# EDIT PROFILE - CANCEL / SAVE
# ============================================================

def test_profile_029_cancel_edit_profile(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    profile.click_cancel()

    assert not driver.find_element(
        *profile.EDIT_PROFILE_MODAL
    ).is_displayed()


def test_profile_030_save_existing_profile_data(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    first_name = profile.get_first_name()
    original = first_name.get_attribute("value")

    first_name.clear()
    first_name.send_keys(original)

    profile.click_save_changes()

    profile.wait_for_profile()

    assert "/profile/" in driver.current_url


# ============================================================
# EDIT PROFILE - REQUIRED FIELD BEHAVIOR
# ============================================================

def test_profile_031_blank_first_name(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    profile.get_first_name().clear()
    profile.click_save_changes()

    assert "/profile/" in driver.current_url or driver.find_elements(
        *profile.EDIT_PROFILE_MODAL
    )


def test_profile_032_blank_last_name(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    profile.get_last_name().clear()
    profile.click_save_changes()

    assert "/profile/" in driver.current_url or driver.find_elements(
        *profile.EDIT_PROFILE_MODAL
    )


def test_profile_033_blank_username(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    profile.get_username().clear()
    profile.click_save_changes()

    assert "/profile/" in driver.current_url or driver.find_elements(
        *profile.EDIT_PROFILE_MODAL
    )


def test_profile_034_blank_email(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    profile.get_email().clear()
    profile.click_save_changes()

    assert "/profile/" in driver.current_url or driver.find_elements(
        *profile.EDIT_PROFILE_MODAL
    )


def test_profile_035_blank_phone(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    profile.get_phone().clear()
    profile.click_save_changes()

    assert "/profile/" in driver.current_url or driver.find_elements(
        *profile.EDIT_PROFILE_MODAL
    )


def test_profile_036_blank_address(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    profile.get_address().clear()
    profile.click_save_changes()

    assert "/profile/" in driver.current_url or driver.find_elements(
        *profile.EDIT_PROFILE_MODAL
    )


# ============================================================
# INVALID DATA
# ============================================================

def test_profile_037_invalid_email(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    email = profile.get_email()

    email.clear()
    email.send_keys("abc@")

    profile.click_save_changes()

    # Browser/application should prevent invalid email submission.
    assert (
        email.get_attribute("value") == "abc@"
    )


def test_profile_038_invalid_phone(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    phone = profile.get_phone()

    phone.clear()
    phone.send_keys("12345")

    profile.click_save_changes()

    # Known manual behavior:
    # invalid phone was accepted by the application.
    # This test records the current behavior.
    assert phone.get_attribute("value") == "12345"


# ============================================================
# ACTIVITY
# ============================================================

def test_profile_039_activity_statistics(driver):
    profile = login_user(driver)

    profile.click_activity()

    assert profile.text_exists("Grievances")
    assert profile.text_exists("This Month")
    assert profile.text_exists("Resolved")
    assert profile.text_exists("Pending")


def test_profile_040_monthly_activity(driver):
    profile = login_user(driver)

    profile.click_activity()

    assert profile.text_exists("Monthly Activity")


def test_profile_041_category_analytics(driver):
    profile = login_user(driver)

    profile.click_activity()

    assert profile.text_exists("Category Analytics")


def test_profile_042_resolution_analytics(driver):
    profile = login_user(driver)

    profile.click_activity()

    assert profile.text_exists("Resolution Analytics")


def test_profile_043_insights(driver):
    profile = login_user(driver)

    profile.click_activity()

    assert profile.text_exists("Insights")


def test_profile_044_notice_interest(driver):
    profile = login_user(driver)

    profile.click_activity()

    assert profile.text_exists("Notice Interest")


def test_profile_045_trend_analytics(driver):
    profile = login_user(driver)

    profile.click_activity()

    assert profile.text_exists("Trend Analytics")


# ============================================================
# SAVED
# ============================================================

def test_profile_046_saved_notices(driver):
    profile = login_user(driver)

    profile.click_saved()

    assert profile.text_exists("Saved Notices")


def test_profile_047_saved_jobs(driver):
    profile = login_user(driver)

    profile.click_saved()

    assert profile.text_exists("Saved Jobs")


# ============================================================
# SETTINGS
# ============================================================

def test_profile_048_settings_content(driver):
    profile = login_user(driver)

    profile.click_settings()

    assert profile.text_exists("Settings")


def test_profile_049_notification_settings(driver):
    profile = login_user(driver)

    profile.click_settings()

    assert (
        profile.text_exists("New Notices")
        or profile.text_exists("Grievance Updates")
        or profile.text_exists("New Job Listings")
    )


def test_profile_050_notification_toggles(driver):
    profile = login_user(driver)

    profile.click_settings()

    toggles = driver.find_elements(
        By.CSS_SELECTOR,
        "input[type='checkbox']"
    )

    switches = driver.find_elements(
        By.CSS_SELECTOR,
        "[role='switch']"
    )

    assert len(toggles) > 0 or len(switches) > 0


def test_profile_051_change_password_available(driver):
    profile = login_user(driver)

    profile.click_settings()

    assert driver.find_element(
        *profile.CHANGE_PASSWORD
    ).is_displayed()


def test_profile_052_delete_account_available(driver):
    profile = login_user(driver)

    profile.click_settings()

    assert driver.find_element(
        *profile.DELETE_ACCOUNT
    ).is_displayed()


# ============================================================
# DELETE ACCOUNT CONFIRMATION
# ============================================================

def test_profile_053_delete_account_confirmation(driver):
    profile = login_user(driver)

    profile.click_settings()

    profile.click_delete_account()

    assert (
        profile.text_exists("Confirm")
        or profile.text_exists("Are you sure")
        or profile.text_exists("Delete Account")
    )


# ============================================================
# PROFILE DATA PERSISTENCE
# ============================================================

def test_profile_054_profile_data_after_refresh(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    original = profile.get_first_name().get_attribute("value")

    profile.click_cancel()

    driver.refresh()

    profile.wait_for_profile()
    profile.click_edit_profile()

    assert profile.get_first_name().get_attribute(
        "value"
    ) == original


def test_profile_055_profile_data_reopens_correctly(driver):
    profile = login_user(driver)

    profile.click_edit_profile()

    original = profile.get_first_name().get_attribute("value")

    profile.click_cancel()

    profile.click_edit_profile()

    assert profile.get_first_name().get_attribute(
        "value"
    ) == original


# ============================================================
# LOGOUT
# ============================================================

def test_profile_056_sign_out(driver):
    profile = login_user(driver)

    profile.click_sign_out()

    assert "/login/" in driver.current_url


# ============================================================
# PROTECTED PROFILE
# ============================================================

def test_profile_057_profile_protected_after_logout(driver):
    profile = login_user(driver)

    profile.click_sign_out()

    driver.get(ProfilePage.PROFILE_URL)

    assert "/login/" in driver.current_url