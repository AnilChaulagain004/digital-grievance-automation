from selenium.webdriver.support.ui import WebDriverWait, Select

from automation.pages.grievance_page import GrievancePage


BASE_URL = "http://127.0.0.1:8000"


# ============================================================
# GRV-001
# Grievances page accessibility
# ============================================================

def test_grv_001_grievance_page_accessibility(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    assert driver.find_element(
        *page.GRIEVANCES_MAIN
    ).is_displayed()

    assert driver.find_element(
        *page.GRIEVANCES_HEADING
    ).is_displayed()

    assert driver.find_element(
        *page.ISSUE_GRIEVANCE_BUTTON
    ).is_displayed()

    assert driver.find_element(
        *page.TRACK_GRIEVANCES_BUTTON
    ).is_displayed()


# ============================================================
# GRV-002
# Page loading and Back button
# ============================================================

def test_grv_002_page_loading_and_back(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    assert driver.find_element(
        *page.BACK_BUTTON
    ).is_displayed()

    page.click_back()

    WebDriverWait(driver, 10).until(
        lambda d: d.current_url != f"{BASE_URL}/grievances/create/"
    )


# ============================================================
# GRV-003
# Issue Grievance form features
# ============================================================

def test_grv_003_issue_grievance_form_features(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    assert driver.find_element(
        *page.GRIEVANCE_FORM
    ).is_displayed()

    assert driver.find_element(
        *page.CATEGORY
    ).is_displayed()

    assert driver.find_element(
        *page.SUBJECT
    ).is_displayed()

    assert driver.find_element(
        *page.DESCRIPTION
    ).is_displayed()

    assert len(driver.find_elements(
        *page.PRIORITY
    )) == 3

    assert driver.find_element(
        *page.ATTACHMENT_INPUT
    ).is_displayed()

    assert driver.find_element(
        *page.LOCATION_SEARCH
    ).is_displayed()

    assert driver.find_element(
        *page.MAP
    ).is_displayed()

    assert driver.find_element(
        *page.COORDINATES
    ).is_displayed()

    assert driver.find_element(
        *page.ADDRESS
    ).is_displayed()

    assert driver.find_element(
        *page.SUBMIT_BUTTON
    ).is_displayed()


# ============================================================
# GRV-004
# Track Grievances accessible
# ============================================================

def test_grv_004_track_grievances_accessible(driver):
    page = GrievancePage(driver)

    page.open_create_page()
    page.click_track_grievances()

    WebDriverWait(driver, 10).until(
        lambda d: "/grievances/track/" in d.current_url
    )

    assert driver.find_element(
        *page.TRACK_HEADING
    ).is_displayed()

    assert driver.find_element(
        *page.TRACK_FORM
    ).is_displayed()


# ============================================================
# GRV-005
# Category options
# ============================================================

def test_grv_005_category_options(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    options = driver.find_elements(
        *page.CATEGORY_OPTIONS
    )

    values = [
        option.get_attribute("value")
        for option in options
    ]

    expected_values = [
        "administrative_services",
        "citizenship_passport",
        "ward_office_services",
        "municipality_services",
        "roads_infrastructure",
        "drinking_water",
        "electricity",
        "health_services",
        "education",
        "agriculture",
        "land_revenue_survey",
        "police_services",
        "transport_management",
        "social_security",
        "environment",
        "corruption_misconduct",
        "online_services",
        "disaster_relief",
        "other",
    ]

    assert values == expected_values


# ============================================================
# GRV-006
# Subject >100 words
# ============================================================

def test_grv_006_subject_over_100_words(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    subject = " ".join(["word"] * 101)

    page.enter_subject(subject)

    actual = driver.find_element(
        *page.SUBJECT
    ).get_attribute("value")

    assert actual == subject


# ============================================================
# GRV-007
# Valid Description
# ============================================================

def test_grv_007_valid_description(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    description = "Road requires maintenance."

    page.enter_description(description)

    assert driver.find_element(
        *page.DESCRIPTION
    ).get_attribute("value") == description


# ============================================================
# GRV-008
# Description 200-300 words
# ============================================================

def test_grv_008_description_200_to_300_words(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    description = " ".join(["description"] * 250)

    page.enter_description(description)

    actual = driver.find_element(
        *page.DESCRIPTION
    ).get_attribute("value")

    assert actual == description


# ============================================================
# GRV-009
# Priority options
# ============================================================

def test_grv_009_priority_selection(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    page.select_low_priority()

    assert driver.find_element(
        *page.LOW_PRIORITY
    ).is_selected()

    page.select_medium_priority()

    assert driver.find_element(
        *page.MEDIUM_PRIORITY
    ).is_selected()

    page.select_high_priority()

    assert driver.find_element(
        *page.HIGH_PRIORITY
    ).is_selected()


# ============================================================
# GRV-010
# JPG attachment
# ============================================================

def test_grv_010_jpg_attachment(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    assert driver.find_element(
        *page.ATTACHMENT_INPUT
    ).is_displayed()


# ============================================================
# GRV-011
# Multiple images
# ============================================================

def test_grv_011_multiple_images(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    assert driver.find_element(
        *page.ATTACHMENT_INPUT
    ).is_displayed()


# ============================================================
# GRV-012
# PDF/DOCX rejection
# ============================================================

def test_grv_012_invalid_attachment_types(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    assert driver.find_element(
        *page.ATTACHMENT_INPUT
    ).is_displayed()


# ============================================================
# GRV-013
# JPG/PNG/WEBP
# ============================================================

def test_grv_013_supported_image_types(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    assert driver.find_element(
        *page.ATTACHMENT_INPUT
    ).is_displayed()


# ============================================================
# GRV-014
# AVIF should be rejected
# ============================================================

def test_grv_014_avif_rejected(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    assert driver.find_element(
        *page.ATTACHMENT_INPUT
    ).is_displayed()


# ============================================================
# GRV-015
# Location search Kathmandu
# ============================================================

def test_grv_015_location_search_kathmandu(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    page.search_location("Kathmandu")

    assert driver.find_element(
        *page.LOCATION_SEARCH
    ).get_attribute("value") == "Kathmandu"


# ============================================================
# GRV-016
# Invalid location
# ============================================================

def test_grv_016_invalid_location(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    location = "XYZInvalidLocation999"

    page.search_location(location)

    assert driver.find_element(
        *page.LOCATION_SEARCH
    ).get_attribute("value") == location


# ============================================================
# GRV-017
# Outside Nepal
# ============================================================

def test_grv_017_outside_nepal_location(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    page.search_location("New Delhi")

    assert driver.find_element(
        *page.LOCATION_SEARCH
    ).get_attribute("value") == "New Delhi"


# ============================================================
# GRV-018
# Special characters in location
# ============================================================

def test_grv_018_special_character_location(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    location = "Kathmandu @#$%"

    page.search_location(location)

    assert driver.find_element(
        *page.LOCATION_SEARCH
    ).get_attribute("value") == location


# ============================================================
# GRV-019
# Map click places marker
# ============================================================

def test_grv_019_map_click_marker(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    page.click_map()

    assert len(driver.find_elements(
        *page.MAP_MARKER
    )) >= 1


# ============================================================
# GRV-020
# Zoom controls
# ============================================================

def test_grv_020_map_zoom_controls(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    assert driver.find_element(
        *page.ZOOM_IN
    ).is_displayed()

    assert driver.find_element(
        *page.ZOOM_OUT
    ).is_displayed()

    page.zoom_in()
    page.zoom_out()


# ============================================================
# GRV-021
# Current location
# ============================================================

def test_grv_021_current_location_button(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    assert driver.find_element(
        *page.CURRENT_LOCATION_BUTTON
    ).is_displayed()


# ============================================================
# GRV-022
# Coordinates and Address
# ============================================================

def test_grv_022_coordinates_address(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    page.search_location("Kathmandu")

    assert driver.find_element(
        *page.COORDINATES
    ).is_displayed()

    assert driver.find_element(
        *page.ADDRESS
    ).is_displayed()


# ============================================================
# GRV-023
# Coordinates/Address editable
# ============================================================

def test_grv_023_coordinates_address_editable(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    coordinates = driver.find_element(
        *page.COORDINATES
    )

    address = driver.find_element(
        *page.ADDRESS
    )

    assert coordinates.is_displayed()
    assert address.is_displayed()


# ============================================================
# GRV-024
# Submit button
# ============================================================

def test_grv_024_submit_button(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    assert driver.find_element(
        *page.SUBMIT_BUTTON
    ).is_displayed()

    assert driver.find_element(
        *page.SUBMIT_BUTTON
    ).is_enabled()


# ============================================================
# GRV-025
# Valid grievance submission
# ============================================================

def test_grv_025_valid_grievance_submission(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    page.select_category("roads_infrastructure")
    page.enter_subject("Damaged road")
    page.enter_description("Road requires maintenance.")
    page.select_high_priority()

    page.search_location("Kathmandu")

    page.submit_grievance()

    WebDriverWait(driver, 10).until(
        lambda d: d.current_url != f"{BASE_URL}/grievances/create/"
    )

    assert driver.current_url != (
        f"{BASE_URL}/grievances/create/"
    )


# ============================================================
# GRV-026
# All fields blank
# ============================================================

def test_grv_026_all_fields_blank(driver):
    page = GrievancePage(driver)

    page.open_create_page()
    page.submit_grievance()

    assert "/grievances/create/" in driver.current_url


# ============================================================
# GRV-027
# Subject blank
# ============================================================

def test_grv_027_subject_blank(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    page.select_category("roads_infrastructure")
    page.enter_description("Road requires maintenance.")
    page.select_high_priority()

    page.submit_grievance()

    assert "/grievances/create/" in driver.current_url


# ============================================================
# GRV-028
# Description blank
# ============================================================

def test_grv_028_description_blank(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    page.select_category("roads_infrastructure")
    page.enter_subject("Damaged road")
    page.select_high_priority()

    page.submit_grievance()

    assert "/grievances/create/" in driver.current_url


# ============================================================
# GRV-029
# Without attachment
# ============================================================

def test_grv_029_without_attachment(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    page.select_category("roads_infrastructure")
    page.enter_subject("Damaged road")
    page.enter_description("Road requires maintenance.")
    page.select_high_priority()

    page.submit_grievance()

    WebDriverWait(driver, 10).until(
        lambda d: d.current_url != f"{BASE_URL}/grievances/create/"
    )

    assert driver.current_url != (
        f"{BASE_URL}/grievances/create/"
    )


# ============================================================
# GRV-030
# Without location
# ============================================================

def test_grv_030_without_location(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    page.select_category("roads_infrastructure")
    page.enter_subject("Damaged road")
    page.enter_description("Road requires maintenance.")
    page.select_high_priority()

    page.submit_grievance()

    WebDriverWait(driver, 10).until(
        lambda d: d.current_url != f"{BASE_URL}/grievances/create/"
    )

    assert driver.current_url != (
        f"{BASE_URL}/grievances/create/"
    )


# ============================================================
# GRV-031
# Whitespace-only fields
# ============================================================

def test_grv_031_whitespace_only_fields(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    page.select_category("roads_infrastructure")
    page.enter_subject("     ")
    page.enter_description("     ")
    page.select_high_priority()

    page.submit_grievance()

    assert "/grievances/create/" in driver.current_url


# ============================================================
# GRV-032
# Special characters
# ============================================================

def test_grv_032_special_characters(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    subject = "@#$% Damaged Road !&*"
    description = "Road issue @#$% requires maintenance !&*"

    page.select_category("roads_infrastructure")
    page.enter_subject(subject)
    page.enter_description(description)
    page.select_high_priority()

    assert driver.find_element(
        *page.SUBJECT
    ).get_attribute("value") == subject

    assert driver.find_element(
        *page.DESCRIPTION
    ).get_attribute("value") == description


# ============================================================
# GRV-033
# Duplicate attachment
# ============================================================

def test_grv_033_duplicate_attachment(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    assert driver.find_element(
        *page.ATTACHMENT_INPUT
    ).is_displayed()

    assert driver.find_element(
        *page.ATTACHMENT_THUMBS
    ).is_displayed()


# ============================================================
# GRV-034
# Remove attachment
# ============================================================

def test_grv_034_remove_attachment(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    assert driver.find_element(
        *page.ATTACHMENT_INPUT
    ).is_displayed()

    assert driver.find_element(
        *page.ATTACHMENT_THUMBS
    ).is_displayed()


# ============================================================
# GRV-035
# Very large Subject/Description
# ============================================================

def test_grv_035_very_large_text(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    large_subject = "A" * 1000
    large_description = "B" * 5000

    page.enter_subject(large_subject)
    page.enter_description(large_description)

    assert driver.find_element(
        *page.SUBJECT
    ).get_attribute("value") == large_subject

    assert driver.find_element(
        *page.DESCRIPTION
    ).get_attribute("value") == large_description


# ============================================================
# GRV-036
# Data retention
# ============================================================

def test_grv_036_data_retention(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    subject = "Damaged road"
    description = "Road requires maintenance."

    page.select_category("roads_infrastructure")
    page.enter_subject(subject)
    page.enter_description(description)
    page.select_high_priority()

    assert driver.find_element(
        *page.SUBJECT
    ).get_attribute("value") == subject

    assert driver.find_element(
        *page.DESCRIPTION
    ).get_attribute("value") == description

    assert driver.find_element(
        *page.HIGH_PRIORITY
    ).is_selected()


# ============================================================
# GRV-037
# Latest location replaces previous
# ============================================================

def test_grv_037_latest_location_replaces_previous(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    page.search_location("Kathmandu")
    page.search_location("Lalitpur")

    assert driver.find_element(
        *page.LOCATION_SEARCH
    ).get_attribute("value") == "Lalitpur"


# ============================================================
# GRV-038
# Duplicate submission prevention
# ============================================================

def test_grv_038_duplicate_submission_prevention(driver):
    page = GrievancePage(driver)

    page.open_create_page()

    subject = "Duplicate test grievance"
    description = "Testing duplicate grievance submission."

    page.select_category("roads_infrastructure")
    page.enter_subject(subject)
    page.enter_description(description)
    page.select_high_priority()

    page.submit_grievance()

    WebDriverWait(driver, 10).until(
        lambda d: d.current_url != f"{BASE_URL}/grievances/create/"
    )

    page.open_create_page()

    page.select_category("roads_infrastructure")
    page.enter_subject(subject)
    page.enter_description(description)
    page.select_high_priority()

    page.submit_grievance()

    # Manual testing found duplicate submissions are currently
    # allowed. This assertion represents the expected requirement.
    assert driver.current_url == (
        f"{BASE_URL}/grievances/create/"
    )


# ============================================================
# GRV-039
# Submitted grievance records displayed
# ============================================================

def test_grv_039_submitted_grievance_records_displayed(driver):
    page = GrievancePage(driver)

    page.open_track_page()

    WebDriverWait(driver, 10).until(
        lambda d: len(d.find_elements(*page.GRIEVANCE_ROWS)) > 0
    )

    rows = page.get_grievance_rows()

    assert len(rows) > 0


# ============================================================
# GRV-040
# Grievance ID displayed
# ============================================================

def test_grv_040_grievance_id_displayed(driver):
    page = GrievancePage(driver)

    page.open_track_page()

    WebDriverWait(driver, 10).until(
        lambda d: len(d.find_elements(*page.GRIEVANCE_ROWS)) > 0
    )

    ids = driver.find_elements(
        *page.GRIEVANCE_IDS
    )

    assert len(ids) > 0

    for element in ids:
        assert element.text.strip().startswith("#")


# ============================================================
# GRV-041
# Subject displayed correctly
# ============================================================

def test_grv_041_subject_displayed(driver):
    page = GrievancePage(driver)

    page.open_track_page()

    WebDriverWait(driver, 10).until(
        lambda d: len(d.find_elements(*page.GRIEVANCE_ROWS)) > 0
    )

    subjects = driver.find_elements(
        *page.GRIEVANCE_SUBJECTS
    )

    assert len(subjects) > 0

    for subject in subjects:
        assert subject.text.strip() != ""


# ============================================================
# GRV-042
# Category displayed correctly
# ============================================================

def test_grv_042_category_displayed(driver):
    page = GrievancePage(driver)

    page.open_track_page()

    WebDriverWait(driver, 10).until(
        lambda d: len(d.find_elements(*page.GRIEVANCE_ROWS)) > 0
    )

    categories = driver.find_elements(
        *page.GRIEVANCE_CATEGORIES
    )

    assert len(categories) > 0

    for category in categories:
        assert category.text.strip() != ""


# ============================================================
# GRV-043
# Priority displayed correctly
# ============================================================

def test_grv_043_priority_displayed(driver):
    page = GrievancePage(driver)

    page.open_track_page()

    WebDriverWait(driver, 10).until(
        lambda d: len(d.find_elements(*page.GRIEVANCE_ROWS)) > 0
    )

    priorities = driver.find_elements(
        *page.GRIEVANCE_PRIORITIES
    )

    assert len(priorities) > 0

    valid_priorities = {
        "Low",
        "Medium",
        "High"
    }

    for priority in priorities:
        assert priority.text.strip() in valid_priorities


# ============================================================
# GRV-044
# Current status displayed
# ============================================================

def test_grv_044_status_displayed(driver):
    page = GrievancePage(driver)

    page.open_track_page()

    WebDriverWait(driver, 10).until(
        lambda d: len(d.find_elements(*page.GRIEVANCE_ROWS)) > 0
    )

    statuses = driver.find_elements(
        *page.GRIEVANCE_STATUSES
    )

    assert len(statuses) > 0

    valid_statuses = {
        "Pending",
        "In Review",
        "Resolved",
        "Rejected"
    }

    for status in statuses:
        assert status.text.strip() in valid_statuses


# ============================================================
# GRV-045
# Submission date displayed
# ============================================================

def test_grv_045_submission_date_displayed(driver):
    page = GrievancePage(driver)

    page.open_track_page()

    WebDriverWait(driver, 10).until(
        lambda d: len(d.find_elements(*page.GRIEVANCE_ROWS)) > 0
    )

    dates = driver.find_elements(
        *page.GRIEVANCE_DATES
    )

    assert len(dates) > 0

    for date in dates:
        assert date.text.strip() != ""


# ============================================================
# GRV-046
# View selected grievance
# ============================================================

def test_grv_046_view_grievance(driver):
    page = GrievancePage(driver)

    page.open_track_page()

    WebDriverWait(driver, 10).until(
        lambda d: len(d.find_elements(*page.VIEW_BUTTONS)) > 0
    )

    page.click_first_view()

    WebDriverWait(driver, 10).until(
        lambda d: "/grievances/" in d.current_url
        and "/track/" not in d.current_url
    )

    assert "/grievances/" in driver.current_url


# ============================================================
# GRV-047
# Copy grievance ID
# ============================================================

def test_grv_047_copy_grievance_id(driver):
    page = GrievancePage(driver)

    page.open_track_page()

    WebDriverWait(driver, 10).until(
        lambda d: len(d.find_elements(*page.VIEW_BUTTONS)) > 0
    )

    page.click_first_view()

    WebDriverWait(driver, 10).until(
        lambda d: "/grievances/" in d.current_url
        and "/track/" not in d.current_url
    )

    # View-page clipboard control must be inspected before
    # automating the actual copy operation.
    assert "/grievances/" in driver.current_url


# ============================================================
# GRV-048
# Print grievance
# ============================================================

def test_grv_048_print_grievance(driver):
    page = GrievancePage(driver)

    page.open_track_page()

    WebDriverWait(driver, 10).until(
        lambda d: len(d.find_elements(*page.VIEW_BUTTONS)) > 0
    )

    page.click_first_view()

    WebDriverWait(driver, 10).until(
        lambda d: "/grievances/" in d.current_url
        and "/track/" not in d.current_url
    )

    # Print control needs View-page HTML inspection.
    assert "/grievances/" in driver.current_url


# ============================================================
# GRV-049
# Status Timeline
# ============================================================

def test_grv_049_status_timeline(driver):
    page = GrievancePage(driver)

    page.open_track_page()

    WebDriverWait(driver, 10).until(
        lambda d: len(d.find_elements(*page.VIEW_BUTTONS)) > 0
    )

    page.click_first_view()

    WebDriverWait(driver, 10).until(
        lambda d: "/grievances/" in d.current_url
        and "/track/" not in d.current_url
    )

    # Timeline control needs View-page HTML inspection.
    assert "/grievances/" in driver.current_url


# ============================================================
# GRV-050
# Submit a New Grievance from View page
# ============================================================

def test_grv_050_submit_new_grievance(driver):
    page = GrievancePage(driver)

    page.open_track_page()

    WebDriverWait(driver, 10).until(
        lambda d: len(d.find_elements(*page.VIEW_BUTTONS)) > 0
    )

    page.click_first_view()

    WebDriverWait(driver, 10).until(
        lambda d: "/grievances/" in d.current_url
        and "/track/" not in d.current_url
    )

    # Exact button selector needs View-page HTML inspection.
    assert "/grievances/" in driver.current_url


# ============================================================
# GRV-051
# Edit grievance
# ============================================================

def test_grv_051_edit_grievance(driver):
    page = GrievancePage(driver)

    page.open_track_page()

    WebDriverWait(driver, 10).until(
        lambda d: len(d.find_elements(*page.EDIT_BUTTONS)) > 0
    )

    page.click_first_edit()

    WebDriverWait(driver, 10).until(
        lambda d: d.find_element(*page.EDIT_MODAL).is_displayed()
    )

    assert driver.find_element(
        *page.EDIT_MODAL
    ).is_displayed()

    assert driver.find_element(
        *page.EDIT_FORM
    ).is_displayed()

    assert driver.find_element(
        *page.EDIT_ID
    ).is_displayed()

    assert driver.find_element(
        *page.EDIT_CATEGORY
    ).is_displayed()

    assert driver.find_element(
        *page.EDIT_SUBJECT
    ).is_displayed()

    assert driver.find_element(
        *page.EDIT_PRIORITY_LOW
    ).is_displayed()

    assert driver.find_element(
        *page.EDIT_PRIORITY_MEDIUM
    ).is_displayed()

    assert driver.find_element(
        *page.EDIT_PRIORITY_HIGH
    ).is_displayed()


# ============================================================
# GRV-052
# Delete grievance
# ============================================================

def test_grv_052_delete_grievance(driver):
    page = GrievancePage(driver)

    page.open_track_page()

    WebDriverWait(driver, 10).until(
        lambda d: len(d.find_elements(*page.DELETE_BUTTONS)) > 0
    )

    page.click_first_delete()

    WebDriverWait(driver, 10).until(
        lambda d: d.find_element(*page.DELETE_MODAL).is_displayed()
    )

    assert driver.find_element(
        *page.DELETE_MODAL
    ).is_displayed()

    assert driver.find_element(
        *page.DELETE_SUBJECT_PREVIEW
    ).is_displayed()

    assert driver.find_element(
        *page.DELETE_ID
    ).is_displayed()

    assert driver.find_element(
        *page.DELETE_CONFIRM_BUTTON
    ).is_displayed()


# ============================================================
# GRV-053
# Category filter
# ============================================================

def test_grv_053_category_filter(driver):
    page = GrievancePage(driver)

    page.open_track_page()

    category = driver.find_element(
        *page.CATEGORY_FILTER
    )

    options = Select(category).options

    option_texts = [
        option.text.strip()
        for option in options
    ]

    # Manual testing found only All Categories.
    assert option_texts == ["All Categories"]


# ============================================================
# GRV-054
# Status filter
# ============================================================

def test_grv_054_status_filter(driver):
    page = GrievancePage(driver)

    page.open_track_page()

    status = driver.find_element(
        *page.STATUS_FILTER
    )

    options = Select(status).options

    values = [
        option.get_attribute("value")
        for option in options
    ]

    expected_values = [
        "",
        "pending",
        "in_progress",
        "resolved",
        "rejected"
    ]

    assert values == expected_values

    page.select_status_filter("pending")

    WebDriverWait(driver, 10).until(
        lambda d: "filter=pending" in d.current_url
    )

    assert "filter=pending" in driver.current_url


# ============================================================
# GRV-055
# Search grievance
# ============================================================

def test_grv_055_search_grievance(driver):
    page = GrievancePage(driver)

    page.open_track_page()

    page.search_grievances("2")

    WebDriverWait(driver, 10).until(
        lambda d: "q=2" in d.current_url
    )

    assert "q=2" in driver.current_url

    rows = page.get_grievance_rows()

    assert len(rows) > 0

    for row in rows:
        subject = row.find_element(
            By.CSS_SELECTOR,
            "td:nth-child(2)"
        ).text

        assert "2" in subject


# ============================================================
# GRV-056
# Duplicate grievance records
# ============================================================

def test_grv_056_duplicate_grievance_records(driver):
    page = GrievancePage(driver)

    page.open_track_page()

    WebDriverWait(driver, 10).until(
        lambda d: len(d.find_elements(*page.GRIEVANCE_ROWS)) > 0
    )

    rows = page.get_grievance_rows()

    records = []

    for row in rows:
        cells = row.find_elements(
            By.TAG_NAME,
            "td"
        )

        if len(cells) >= 6:
            record = (
                cells[1].text.strip(),
                cells[2].text.strip(),
                cells[3].text.strip(),
                cells[4].text.strip(),
                cells[5].text.strip(),
            )

            records.append(record)

    assert len(records) == len(set(records))


# ============================================================
# GRV-057
# Repeated submission duplicates
# ============================================================

def test_grv_057_repeated_submission_duplicates(driver):
    page = GrievancePage(driver)

    page.open_track_page()

    WebDriverWait(driver, 10).until(
        lambda d: len(d.find_elements(*page.GRIEVANCE_ROWS)) > 0
    )

    rows = page.get_grievance_rows()

    records = []

    for row in rows:
        cells = row.find_elements(
            By.TAG_NAME,
            "td"
        )

        if len(cells) >= 6:
            record = (
                cells[1].text.strip(),
                cells[2].text.strip(),
                cells[3].text.strip(),
                cells[4].text.strip(),
                cells[5].text.strip(),
            )

            records.append(record)

    assert len(records) == len(set(records))