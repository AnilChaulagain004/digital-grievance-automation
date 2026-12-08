import pytest
from datetime import date, timedelta
from uuid import uuid4

from pages.registration_page import RegistrationPage


# ============================================================
# Test Data
# ============================================================

VALID_FULL_NAME = "Anil QA"
UNIQUE_ID = uuid4().hex[:8]
VALID_EMAIL = f"anilreg{UNIQUE_ID}@gmail.com"
VALID_USERNAME = f"anilqa{UNIQUE_ID}"
VALID_PASSWORD = "Test@1234"

SHORT_PASSWORD = "Te@123"
NO_UPPERCASE_PASSWORD = "test@1234"
NO_NUMBER_PASSWORD = "Test@abcd"
NO_SPECIAL_PASSWORD = "Test1234"

SHORT_USERNAME = "ab"
LONG_USERNAME = "abcdefghijklmnopqrstu"
INVALID_USERNAME = "anil-qa@01"
INVALID_EMAIL = "anil@"
PHONE_SUFFIX = str(uuid4().int % 100000000).zfill(8)
VALID_PHONE = f"98{PHONE_SUFFIX}"
FORMATTED_VALID_PHONE = f"+977{VALID_PHONE}"


# ============================================================
# Helper
# ============================================================

def open_registration(driver):
    registration_page = RegistrationPage(driver)

    registration_page.open_from_login()
    registration_page.click_create_one()

    assert registration_page.is_step1_displayed()

    return registration_page


def fill_valid_account_information(registration_page):
    registration_page.enter_full_name(VALID_FULL_NAME)
    registration_page.enter_email(VALID_EMAIL)
    registration_page.enter_username(VALID_USERNAME)
    registration_page.enter_password(VALID_PASSWORD)
    registration_page.enter_confirm_password(VALID_PASSWORD)


def fill_account_information(registration_page, email, username):
    registration_page.enter_full_name(VALID_FULL_NAME)
    registration_page.enter_email(email)
    registration_page.enter_username(username)
    registration_page.enter_password(VALID_PASSWORD)
    registration_page.enter_confirm_password(VALID_PASSWORD)


def fill_valid_personal_information(registration_page, phone=VALID_PHONE):
    registration_page.enter_phone(phone)
    registration_page.enter_dob("2000-01-15")
    registration_page.enter_gender("Male")
    registration_page.enter_address("Kathmandu")
    registration_page.enter_city("Kathmandu")


# ============================================================
# REG-001
# Verify that the user can access the Create Account page
# ============================================================

def test_reg_001_registration_page_access(driver):
    registration_page = open_registration(driver)

    assert registration_page.is_step1_displayed()


# ============================================================
# REG-002
# Verify that all Account fields and controls are displayed
# ============================================================

def test_reg_002_account_step_ui(driver):
    registration_page = open_registration(driver)

    assert registration_page.full_name_field().is_displayed()
    assert registration_page.email_field().is_displayed()
    assert registration_page.username_field().is_displayed()
    assert registration_page.password_field().is_displayed()
    assert registration_page.confirm_password_field().is_displayed()

    registration_page.click_step1_continue()


# ============================================================
# REG-003
# Verify that the user cannot continue with all Account fields empty
# ============================================================

def test_reg_003_all_account_fields_empty(driver):
    registration_page = open_registration(driver)

    registration_page.click_step1_continue()

    assert registration_page.is_step1_displayed()


# ============================================================
# REG-004
# Verify that Full Name is mandatory
# ============================================================

def test_reg_004_full_name_required(driver):
    registration_page = open_registration(driver)

    registration_page.enter_email(VALID_EMAIL)
    registration_page.enter_username(VALID_USERNAME)
    registration_page.enter_password(VALID_PASSWORD)
    registration_page.enter_confirm_password(VALID_PASSWORD)

    registration_page.click_step1_continue()

    assert registration_page.is_step1_displayed()
    assert registration_page.name_error() != ""


# ============================================================
# REG-005
# Verify that Email Address is mandatory
# ============================================================

def test_reg_005_email_required(driver):
    registration_page = open_registration(driver)

    registration_page.enter_full_name(VALID_FULL_NAME)
    registration_page.enter_username(VALID_USERNAME)
    registration_page.enter_password(VALID_PASSWORD)
    registration_page.enter_confirm_password(VALID_PASSWORD)

    registration_page.click_step1_continue()

    assert registration_page.is_step1_displayed()
    assert registration_page.email_error() != ""


# ============================================================
# REG-006
# Verify that Username is mandatory
# ============================================================

def test_reg_006_username_required(driver):
    registration_page = open_registration(driver)

    registration_page.enter_full_name(VALID_FULL_NAME)
    registration_page.enter_email(VALID_EMAIL)
    registration_page.enter_password(VALID_PASSWORD)
    registration_page.enter_confirm_password(VALID_PASSWORD)

    registration_page.click_step1_continue()

    assert registration_page.is_step1_displayed()


# ============================================================
# REG-007
# Verify that Password is mandatory
# ============================================================

def test_reg_007_password_required(driver):
    registration_page = open_registration(driver)

    registration_page.enter_full_name(VALID_FULL_NAME)
    registration_page.enter_email(VALID_EMAIL)
    registration_page.enter_username(VALID_USERNAME)

    registration_page.click_step1_continue()

    assert registration_page.is_step1_displayed()
    assert registration_page.password_error() != ""


# ============================================================
# REG-008
# Verify that Confirm Password must match Password
# ============================================================

def test_reg_008_password_confirmation_mismatch(driver):
    registration_page = open_registration(driver)

    registration_page.enter_full_name(VALID_FULL_NAME)
    registration_page.enter_email(VALID_EMAIL)
    registration_page.enter_username(VALID_USERNAME)
    registration_page.enter_password("Test@1234")
    registration_page.enter_confirm_password("Test@5678")

    registration_page.click_step1_continue()

    assert registration_page.is_step1_displayed()
    assert registration_page.password_match_error() != ""


# ============================================================
# REG-009
# Verify that Password requires at least 8 characters
# ============================================================

def test_reg_009_password_minimum_length(driver):
    registration_page = open_registration(driver)

    registration_page.enter_full_name(VALID_FULL_NAME)
    registration_page.enter_email(VALID_EMAIL)
    registration_page.enter_username(VALID_USERNAME)
    registration_page.enter_password(SHORT_PASSWORD)
    registration_page.enter_confirm_password(SHORT_PASSWORD)

    registration_page.click_step1_continue()

    assert registration_page.is_step1_displayed()
    assert registration_page.password_error() != ""


# ============================================================
# REG-010
# Verify that Password requires an uppercase letter
# ============================================================

def test_reg_010_password_requires_uppercase(driver):
    registration_page = open_registration(driver)

    registration_page.enter_full_name(VALID_FULL_NAME)
    registration_page.enter_email(VALID_EMAIL)
    registration_page.enter_username(VALID_USERNAME)
    registration_page.enter_password(NO_UPPERCASE_PASSWORD)
    registration_page.enter_confirm_password(NO_UPPERCASE_PASSWORD)

    registration_page.click_step1_continue()

    assert registration_page.password_error() != ""


# ============================================================
# REG-011
# Verify that Password requires a number
# ============================================================

def test_reg_011_password_requires_number(driver):
    registration_page = open_registration(driver)

    registration_page.enter_full_name(VALID_FULL_NAME)
    registration_page.enter_email(VALID_EMAIL)
    registration_page.enter_username(VALID_USERNAME)
    registration_page.enter_password(NO_NUMBER_PASSWORD)
    registration_page.enter_confirm_password(NO_NUMBER_PASSWORD)

    registration_page.click_step1_continue()

    assert registration_page.is_step1_displayed()
    assert registration_page.password_error() != ""


# ============================================================
# REG-012
# Verify that Password requires a special character
# ============================================================

def test_reg_012_password_requires_special_character(driver):
    registration_page = open_registration(driver)

    registration_page.enter_full_name(VALID_FULL_NAME)
    registration_page.enter_email(VALID_EMAIL)
    registration_page.enter_username(VALID_USERNAME)
    registration_page.enter_password(NO_SPECIAL_PASSWORD)
    registration_page.enter_confirm_password(NO_SPECIAL_PASSWORD)

    registration_page.click_step1_continue()

    assert registration_page.is_step1_displayed()
    assert registration_page.password_error() != ""


# ============================================================
# REG-013
# Verify minimum Username length
# ============================================================

def test_reg_013_username_minimum_length(driver):
    registration_page = open_registration(driver)

    registration_page.enter_full_name(VALID_FULL_NAME)
    registration_page.enter_email(VALID_EMAIL)
    registration_page.enter_username(SHORT_USERNAME)
    registration_page.enter_password(VALID_PASSWORD)
    registration_page.enter_confirm_password(VALID_PASSWORD)

    registration_page.click_step1_continue()

    assert registration_page.is_step1_displayed()
    assert registration_page.username_status() != ""


# ============================================================
# REG-014
# Verify maximum Username length
# ============================================================

def test_reg_014_username_maximum_length(driver):
    registration_page = open_registration(driver)

    registration_page.enter_full_name(VALID_FULL_NAME)
    registration_page.enter_email(VALID_EMAIL)
    registration_page.enter_username(LONG_USERNAME)
    registration_page.enter_password(VALID_PASSWORD)
    registration_page.enter_confirm_password(VALID_PASSWORD)

    registration_page.click_step1_continue()

    assert registration_page.is_step1_displayed()


# ============================================================
# REG-015
# Verify Username character validation
# ============================================================

def test_reg_015_username_invalid_characters(driver):
    registration_page = open_registration(driver)

    registration_page.enter_full_name(VALID_FULL_NAME)
    registration_page.enter_email(VALID_EMAIL)
    registration_page.enter_username(INVALID_USERNAME)
    registration_page.enter_password(VALID_PASSWORD)
    registration_page.enter_confirm_password(VALID_PASSWORD)

    registration_page.click_step1_continue()

    assert registration_page.is_step1_displayed()


# ============================================================
# REG-016
# Verify invalid Email Address is rejected
# ============================================================

def test_reg_016_invalid_email(driver):
    registration_page = open_registration(driver)

    registration_page.enter_full_name(VALID_FULL_NAME)
    registration_page.enter_email(INVALID_EMAIL)
    registration_page.enter_username(VALID_USERNAME)
    registration_page.enter_password(VALID_PASSWORD)
    registration_page.enter_confirm_password(VALID_PASSWORD)

    registration_page.click_step1_continue()

    assert registration_page.is_step1_displayed()
    assert registration_page.email_error() != ""


# ============================================================
# REG-017
# Verify duplicate Email Address cannot be registered
# ============================================================

def test_reg_017_duplicate_email(driver):
    registration_page = open_registration(driver)

    registration_page.enter_full_name(VALID_FULL_NAME)
    registration_page.enter_email("test1@g.com")
    registration_page.enter_username(VALID_USERNAME)
    registration_page.enter_password(VALID_PASSWORD)
    registration_page.enter_confirm_password(VALID_PASSWORD)

    registration_page.click_step1_continue()

    assert registration_page.is_step1_displayed()
    assert registration_page.wait_for_email_error() != ""


# ============================================================
# REG-018
# Verify duplicate Username cannot be registered
# ============================================================

def test_reg_018_duplicate_username(driver):
    registration_page = open_registration(driver)

    registration_page.enter_full_name(VALID_FULL_NAME)
    registration_page.enter_email(VALID_EMAIL)
    registration_page.enter_username("ram")
    registration_page.enter_password(VALID_PASSWORD)
    registration_page.enter_confirm_password(VALID_PASSWORD)

    registration_page.click_step1_continue()

    assert registration_page.is_step1_displayed()
    assert registration_page.wait_for_username_status() != ""


# ============================================================
# REG-019
# Verify navigation from Account to Personal Information
# ============================================================

def test_reg_019_personal_information_navigation(driver):
    registration_page = open_registration(driver)

    fill_valid_account_information(registration_page)

    registration_page.click_step1_continue()

    assert registration_page.is_step2_displayed()
# ============================================================
# REG-020 - Personal Information UI
# ============================================================

def test_reg_020_personal_information_ui(driver):
    registration_page = open_registration(driver)

    fill_valid_account_information(registration_page)
    registration_page.click_step1_continue()

    assert registration_page.is_step2_displayed()

    assert registration_page.profile_picture_button().is_displayed()
    assert registration_page.phone_field().is_displayed()
    assert registration_page.dob_field().is_displayed()
    assert registration_page.gender_field().is_displayed()
    assert registration_page.address_field().is_displayed()
    assert registration_page.city_field().is_displayed()


# ============================================================
# REG-021 - Profile Picture is Optional
# ============================================================

def test_reg_021_profile_picture_optional(driver):
    registration_page = open_registration(driver)

    fill_valid_account_information(registration_page)
    registration_page.click_step1_continue()

    fill_valid_personal_information(registration_page)

    registration_page.click_step2_continue()

    assert registration_page.is_step3_displayed()


# ============================================================
# REG-022 - Valid Phone Number
# ============================================================

def test_reg_022_valid_phone_number(driver):
    registration_page = open_registration(driver)

    fill_valid_account_information(registration_page)
    registration_page.click_step1_continue()

    fill_valid_personal_information(registration_page)

    registration_page.click_step2_continue()

    assert registration_page.is_step3_displayed()


# ============================================================
# REG-023 - Invalid Phone Number
# ============================================================

def test_reg_023_invalid_phone_number(driver):
    registration_page = open_registration(driver)

    fill_valid_account_information(registration_page)
    registration_page.click_step1_continue()

    registration_page.enter_phone("1234567")
    registration_page.enter_dob("2000-01-15")
    registration_page.enter_gender("Male")
    registration_page.enter_address("Kathmandu")
    registration_page.enter_city("Kathmandu")

    registration_page.click_step2_continue()

    assert registration_page.phone_error() != ""


# ============================================================
# REG-024 - Alphabetic Phone Number
# ============================================================

def test_reg_024_alphabetic_phone_number(driver):
    registration_page = open_registration(driver)

    fill_valid_account_information(registration_page)
    registration_page.click_step1_continue()

    registration_page.enter_phone("abcdefghij")
    registration_page.enter_dob("2000-01-15")
    registration_page.enter_gender("Male")
    registration_page.enter_address("Kathmandu")
    registration_page.enter_city("Kathmandu")

    registration_page.click_step2_continue()

    assert registration_page.phone_error() != ""


# ============================================================
# REG-025 - Future Date of Birth
# ============================================================

def test_reg_025_future_date_of_birth(driver):
    registration_page = open_registration(driver)

    fill_valid_account_information(registration_page)
    registration_page.click_step1_continue()

    registration_page.enter_phone(VALID_PHONE)
    registration_page.enter_dob((date.today() + timedelta(days=1)).isoformat())
    registration_page.enter_gender("Male")
    registration_page.enter_address("Kathmandu")
    registration_page.enter_city("Kathmandu")

    registration_page.click_step2_continue()

    assert registration_page.dob_error() != ""


# ============================================================
# REG-026 - Valid Date of Birth
# ============================================================

def test_reg_026_valid_date_of_birth(driver):
    registration_page = open_registration(driver)

    fill_valid_account_information(registration_page)
    registration_page.click_step1_continue()

    fill_valid_personal_information(registration_page)

    registration_page.click_step2_continue()

    assert registration_page.is_step3_displayed()


# ============================================================
# REG-027 - Gender Dropdown Options
# ============================================================

def test_reg_027_gender_dropdown_options(driver):
    registration_page = open_registration(driver)

    fill_valid_account_information(registration_page)
    registration_page.click_step1_continue()

    options = registration_page.gender_options()

    option_texts = [option.text for option in options]

    assert "Male" in option_texts
    assert "Female" in option_texts
    assert "Other" in option_texts
    assert "Prefer not to say" in option_texts


# ============================================================
# REG-028 - Personal Information Required Fields
# ============================================================

def test_reg_028_personal_information_required_fields(driver):
    registration_page = open_registration(driver)

    fill_valid_account_information(registration_page)
    registration_page.click_step1_continue()

    registration_page.click_step2_continue()

    assert registration_page.is_step2_displayed()


# ============================================================
# REG-031 - Valid Personal Information to Review
# ============================================================

def test_reg_031_valid_personal_information_to_review(driver):
    registration_page = open_registration(driver)

    fill_valid_account_information(registration_page)
    registration_page.click_step1_continue()

    fill_valid_personal_information(registration_page)

    registration_page.click_step2_continue()

    assert registration_page.is_step3_displayed()


# ============================================================
# REG-033 - Review Page UI
# ============================================================

def test_reg_033_review_page_ui(driver):
    registration_page = open_registration(driver)

    fill_valid_account_information(registration_page)
    registration_page.click_step1_continue()

    fill_valid_personal_information(registration_page)

    registration_page.click_step2_continue()

    assert registration_page.is_step3_displayed()

    assert registration_page.review_name().is_displayed()
    assert registration_page.review_email().is_displayed()
    assert registration_page.review_username().is_displayed()
    assert registration_page.review_phone().is_displayed()
    assert registration_page.review_dob().is_displayed()
    assert registration_page.review_gender().is_displayed()
    assert registration_page.review_city().is_displayed()


# ============================================================
# REG-034 - Review Account Data
# ============================================================

def test_reg_034_review_account_data(driver):
    registration_page = open_registration(driver)

    fill_valid_account_information(registration_page)
    registration_page.click_step1_continue()

    fill_valid_personal_information(registration_page)

    registration_page.click_step2_continue()

    assert registration_page.review_name().text == VALID_FULL_NAME
    assert registration_page.review_email().text == VALID_EMAIL
    assert registration_page.review_username().text == VALID_USERNAME


# ============================================================
# REG-035 - Review Personal Data
# ============================================================

def test_reg_035_review_personal_data(driver):
    registration_page = open_registration(driver)

    fill_valid_account_information(registration_page)
    registration_page.click_step1_continue()

    fill_valid_personal_information(registration_page)

    registration_page.click_step2_continue()

    assert registration_page.review_phone().text == FORMATTED_VALID_PHONE
    assert registration_page.review_dob().text == "2000-01-15"
    assert registration_page.review_gender().text == "Male"
    assert registration_page.review_city().text == "Kathmandu"


# ============================================================
# REG-036 - Profile Picture on Review
# ============================================================

def test_reg_036_profile_picture_on_review(driver):
    registration_page = open_registration(driver)

    fill_valid_account_information(registration_page)
    registration_page.click_step1_continue()

    fill_valid_personal_information(registration_page)

    # Add a valid image path here when testing the upload.
    # registration_page.upload_profile_picture(
    #     r"E:\Manual and automation test\test_data\abc.png"
    # )

    registration_page.click_step2_continue()

    assert registration_page.is_step3_displayed()


# ============================================================
# REG-037 - Edit Account Information
# ============================================================

def test_reg_037_edit_account_information(driver):
    registration_page = open_registration(driver)

    fill_valid_account_information(registration_page)
    registration_page.click_step1_continue()

    fill_valid_personal_information(registration_page)

    registration_page.click_step2_continue()
    assert registration_page.is_step3_displayed()

    registration_page.click_step3_back()

    assert registration_page.is_step2_displayed()

    registration_page.click_step2_back()

    assert registration_page.is_step1_displayed()


# ============================================================
# REG-038 - Edit Personal Information
# ============================================================

def test_reg_038_edit_personal_information(driver):
    registration_page = open_registration(driver)

    fill_valid_account_information(registration_page)
    registration_page.click_step1_continue()

    fill_valid_personal_information(registration_page)

    registration_page.click_step2_continue()

    assert registration_page.is_step3_displayed()

    registration_page.click_step3_back()

    assert registration_page.is_step2_displayed()


# ============================================================
# REG-039 - Review Back and Data Preservation
# ============================================================

def test_reg_039_review_back_data_preservation(driver):
    registration_page = open_registration(driver)

    fill_valid_account_information(registration_page)
    registration_page.click_step1_continue()

    fill_valid_personal_information(registration_page)

    registration_page.click_step2_continue()
    assert registration_page.is_step3_displayed()

    registration_page.click_step3_back()

    assert registration_page.phone_field().get_attribute("value") == FORMATTED_VALID_PHONE
    assert registration_page.city_field().get_attribute("value") == "Kathmandu"


# ============================================================
# REG-040 - Successful Registration
# ============================================================

def test_reg_040_successful_registration(driver):
    registration_page = open_registration(driver)

    fill_account_information(
        registration_page,
        f"anilreg{UNIQUE_ID}40@gmail.com",
        f"anilqa{UNIQUE_ID}40",
    )
    registration_page.click_step1_continue()

    fill_valid_personal_information(registration_page, f"97{PHONE_SUFFIX}")

    registration_page.click_step2_continue()
    assert registration_page.is_step3_displayed()

    registration_page.click_create_account()

    assert "/login/" in registration_page.driver.current_url


# ============================================================
# REG-042 - Post Registration Redirect
# ============================================================

def test_reg_042_post_registration_redirect(driver):
    registration_page = open_registration(driver)

    fill_account_information(
        registration_page,
        f"anilreg{UNIQUE_ID}42@gmail.com",
        f"anilqa{UNIQUE_ID}42",
    )
    registration_page.click_step1_continue()

    fill_valid_personal_information(registration_page, f"96{PHONE_SUFFIX}")

    registration_page.click_step2_continue()
    assert registration_page.is_step3_displayed()

    registration_page.click_create_account()

    assert "/login/" in registration_page.driver.current_url
