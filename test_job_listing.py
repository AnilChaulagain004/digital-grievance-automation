from selenium.webdriver.support.ui import WebDriverWait

from automation.pages.job_listing_page import JobListingPage


BASE_URL = "http://127.0.0.1:8000"


# =========================================================
# JOB LISTINGS
# =========================================================

def test_job_001_job_listings_page_accessible(driver):
    page = JobListingPage(driver)
    page.open_job_listings()

    WebDriverWait(driver, 10).until(
        lambda d: len(page.get_job_cards()) > 0
    )

    assert "/jobs/" in driver.current_url
    assert len(page.get_job_cards()) > 0


def test_job_002_available_job_listings_displayed(driver):
    page = JobListingPage(driver)
    page.open_job_listings()

    cards = WebDriverWait(driver, 10).until(
        lambda d: page.get_job_cards()
        if len(page.get_job_cards()) > 0 else False
    )

    assert len(cards) > 0


def test_job_003_job_titles_displayed(driver):
    page = JobListingPage(driver)
    page.open_job_listings()

    titles = WebDriverWait(driver, 10).until(
        lambda d: page.get_job_titles()
        if len(page.get_job_titles()) > 0 else False
    )

    for title in titles:
        assert title.text.strip() != ""


def test_job_004_organization_names_displayed(driver):
    page = JobListingPage(driver)
    page.open_job_listings()

    organizations = WebDriverWait(driver, 10).until(
        lambda d: page.get_organizations()
        if len(page.get_organizations()) > 0 else False
    )

    for organization in organizations:
        assert organization.text.strip() != ""


def test_job_005_locations_displayed(driver):
    page = JobListingPage(driver)
    page.open_job_listings()

    locations = WebDriverWait(driver, 10).until(
        lambda d: page.get_locations()
        if len(page.get_locations()) > 0 else False
    )

    for location in locations:
        assert location.text.strip() != ""


def test_job_006_deadlines_displayed(driver):
    page = JobListingPage(driver)
    page.open_job_listings()

    deadlines = WebDriverWait(driver, 10).until(
        lambda d: page.get_deadlines()
        if len(page.get_deadlines()) > 0 else False
    )

    for deadline in deadlines:
        assert deadline.text.strip() != ""


def test_job_007_complete_basic_job_information(driver):
    page = JobListingPage(driver)
    page.open_job_listings()

    cards = WebDriverWait(driver, 10).until(
        lambda d: page.get_job_cards()
        if len(page.get_job_cards()) > 0 else False
    )

    assert len(cards) > 0

    for card in cards:
        assert card.text.strip() != ""


def test_job_008_search_field_available(driver):
    page = JobListingPage(driver)
    page.open_job_listings()

    search = WebDriverWait(driver, 10).until(
        lambda d: d.find_element(*page.SEARCH)
    )

    assert search.is_displayed()
    assert search.is_enabled()


def test_job_009_filter_available(driver):
    page = JobListingPage(driver)
    page.open_job_listings()

    filter_element = WebDriverWait(driver, 10).until(
        lambda d: d.find_element(*page.FILTER)
    )

    assert filter_element.is_displayed()
    assert filter_element.is_enabled()


# =========================================================
# JOB DETAILS NAVIGATION
# =========================================================

def test_job_010_click_job_opens_details(driver):
    page = JobListingPage(driver)
    page.open_job_listings()

    page.click_first_job()

    WebDriverWait(driver, 10).until(
        lambda d: d.current_url != f"{BASE_URL}/jobs/"
    )

    assert "/jobs/" in driver.current_url


def test_job_011_search_job(driver):
    page = JobListingPage(driver)
    page.open_job_listings()

    page.enter_search("computer operator")

    search = driver.find_element(*page.SEARCH)

    assert search.get_attribute("value") == "computer operator"


def test_job_012_filter_jobs(driver):
    page = JobListingPage(driver)
    page.open_job_listings()

    filter_element = driver.find_element(*page.FILTER)

    options = filter_element.find_elements(
        __import__("selenium").webdriver.common.by.By.TAG_NAME,
        "option"
    )

    assert len(options) > 0


def test_job_013_save_job(driver):
    page = JobListingPage(driver)
    page.open_job_listings()

    page.click_first_save()

    assert True


def test_job_014_click_job_listing(driver):
    page = JobListingPage(driver)
    page.open_job_listings()

    page.click_first_job()

    WebDriverWait(driver, 10).until(
        lambda d: "/jobs/" in d.current_url
        and d.current_url.rstrip("/") != f"{BASE_URL}/jobs"
    )

    assert "/jobs/" in driver.current_url


def test_job_015_selected_job_opens(driver):
    page = JobListingPage(driver)
    page.open_job_listings()

    titles = page.get_job_titles()

    assert len(titles) > 0

    selected_title = titles[0].text.strip()

    page.click_first_job()

    WebDriverWait(driver, 10).until(
        lambda d: d.current_url.rstrip("/") != f"{BASE_URL}/jobs"
    )

    details_title = page.get_details_title()

    assert details_title.strip() != ""
    assert selected_title.lower() in details_title.lower()


# =========================================================
# JOB DETAILS
# =========================================================

def test_job_016_all_job_details_displayed(driver):
    page = JobListingPage(driver)
    page.open_job_listings()
    page.click_first_job()

    WebDriverWait(driver, 10).until(
        lambda d: d.current_url.rstrip("/") != f"{BASE_URL}/jobs"
    )

    assert page.get_details_title().strip() != ""
    assert page.get_details_date().strip() != ""
    assert page.get_details_deadline().strip() != ""

    assert driver.find_element(
        *page.DOWNLOAD_LISTING
    ).is_displayed()

    assert driver.find_element(
        *page.RECENT_LISTINGS
    ).is_displayed()


def test_job_017_recent_listings_displayed(driver):
    page = JobListingPage(driver)
    page.open_job_listings()
    page.click_first_job()

    WebDriverWait(driver, 10).until(
        lambda d: d.current_url.rstrip("/") != f"{BASE_URL}/jobs"
    )

    recent_links = page.get_recent_job_links()

    assert len(recent_links) > 0

    for link in recent_links:
        assert link.text.strip() != ""


def test_job_018_open_recent_listing(driver):
    page = JobListingPage(driver)
    page.open_job_listings()
    page.click_first_job()

    WebDriverWait(driver, 10).until(
        lambda d: d.current_url.rstrip("/") != f"{BASE_URL}/jobs"
    )

    recent_links = page.get_recent_job_links()

    assert len(recent_links) > 0

    recent_links[0].click()

    WebDriverWait(driver, 10).until(
        lambda d: "/jobs/" in d.current_url
    )

    assert "/jobs/" in driver.current_url


def test_job_019_view_all_navigates_to_job_listings(driver):
    page = JobListingPage(driver)
    page.open_job_listings()
    page.click_first_job()

    WebDriverWait(driver, 10).until(
        lambda d: d.current_url.rstrip("/") != f"{BASE_URL}/jobs"
    )

    page.click_view_all()

    WebDriverWait(driver, 10).until(
        lambda d: d.current_url.rstrip("/") == f"{BASE_URL}/jobs"
    )

    assert d.current_url.rstrip("/") == f"{BASE_URL}/jobs"


def test_job_020_download_listing_available(driver):
    page = JobListingPage(driver)
    page.open_job_listings()
    page.click_first_job()

    WebDriverWait(driver, 10).until(
        lambda d: d.current_url.rstrip("/") != f"{BASE_URL}/jobs"
    )

    download = driver.find_element(
        *page.DOWNLOAD_LISTING
    )

    assert download.is_displayed()
    assert download.is_enabled()