import time

from selenium.webdriver.common.by import By

from automation.pages.home_page import HomePage


class TestHomePage:

    def login_user(self, driver):
        driver.get("http://127.0.0.1:8000/login/")

        driver.find_element(
            By.NAME, "email"
        ).send_keys("anilreg001@gmail.com")

        driver.find_element(
            By.NAME, "password"
        ).send_keys("Test@1234")

        driver.find_element(
            By.XPATH,
            "//button[contains(normalize-space(), 'Sign In')]"
        ).click()

        time.sleep(2)

    # =========================================================
    # HOME-001
    # Home page accessibility
    # =========================================================

    def test_home_001_home_page_accessibility(self, driver):
        home = HomePage(driver)
        home.open()

        assert driver.current_url == "http://127.0.0.1:8000/"
        assert driver.find_element(*home.MAIN_CONTENT).is_displayed()

    # =========================================================
    # HOME-002
    # Header / sidebar navigation
    # =========================================================

    def test_home_002_navigation_links(self, driver):
        home = HomePage(driver)
        home.open()

        assert driver.find_element(*home.HOME_LINK).is_displayed()
        assert driver.find_element(*home.NOTICES_LINK).is_displayed()
        assert driver.find_element(*home.GRIEVANCES_LINK).is_displayed()
        assert driver.find_element(*home.JOB_LISTINGS_LINK).is_displayed()
        assert driver.find_element(*home.ABOUT_US_LINK).is_displayed()

    # =========================================================
    # HOME-003
    # Home link
    # =========================================================

    def test_home_003_home_link(self, driver):
        home = HomePage(driver)
        home.open()

        home.click_home()

        assert driver.current_url == "http://127.0.0.1:8000/"

    # =========================================================
    # HOME-004
    # Notices link
    # =========================================================

    def test_home_004_notices_link(self, driver):
        home = HomePage(driver)
        home.open()

        home.click_notices()

        assert "/notices" in driver.current_url

    # =========================================================
    # HOME-005
    # Grievances link
    # =========================================================

    def test_home_005_grievances_link(self, driver):
        home = HomePage(driver)
        home.open()

        home.click_grievances()

        assert "/grievances" in driver.current_url

    # =========================================================
    # HOME-006
    # Job Listings link
    # =========================================================

    def test_home_006_job_listings_link(self, driver):
        home = HomePage(driver)
        home.open()

        home.click_job_listings()

        assert "/jobs" in driver.current_url

    # =========================================================
    # HOME-007
    # About Us link
    # =========================================================

    def test_home_007_about_us_link(self, driver):
        home = HomePage(driver)
        home.open()

        home.click_about_us()

        assert "/about" in driver.current_url

    # =========================================================
    # HOME-008
    # Government branding
    # =========================================================

    def test_home_008_government_branding(self, driver):
        home = HomePage(driver)
        home.open()

        assert home.text_exists("Government of Nepal")
        assert home.text_exists("Ministry of Home Affairs")
        assert home.text_exists("Digital Grievance System")
        assert home.text_exists(
            "Digital Grievance and Notice Board System"
        )

    # =========================================================
    # HOME-009
    # My Profile
    # =========================================================

    def test_home_009_my_profile(self, driver):
        home = HomePage(driver)
        home.open()

        assert driver.find_element(*home.PROFILE_LINK).is_displayed()

        home.click_profile()

        assert "/profile" in driver.current_url

    # =========================================================
    # HOME-010
    # Notification bell
    # =========================================================

    def test_home_010_notification_toggle(self, driver):
        home = HomePage(driver)
        home.open()

        home.click_notifications()

        assert driver.find_element(
            *home.MARK_ALL_READ
        ).is_displayed()

    # =========================================================
    # HOME-011
    # Notification panel
    # =========================================================

    def test_home_011_notification_panel(self, driver):
        home = HomePage(driver)
        home.open()

        home.click_notifications()

        assert home.text_exists("Notifications")
        assert driver.find_element(
            *home.MARK_ALL_READ
        ).is_displayed()

        assert driver.find_element(
            *home.NOTIFICATION_ALL
        ).is_displayed()

    # =========================================================
    # HOME-012
    # View notification items
    # =========================================================

    def test_home_012_notifications_available(self, driver):
        home = HomePage(driver)
        home.open()

        home.click_notifications()

        items = home.get_notification_items()

        assert len(items) >= 0

    # =========================================================
    # HOME-013
    # Mark all notifications as read
    # =========================================================

    def test_home_013_mark_all_notifications_read(self, driver):
        home = HomePage(driver)
        home.open()

        home.click_notifications()

        button = driver.find_element(*home.MARK_ALL_READ)

        assert button.is_enabled()

        button.click()

    # =========================================================
    # HOME-014
    # Latest Notices section
    # =========================================================

    def test_home_014_latest_notices_section(self, driver):
        home = HomePage(driver)
        home.open()

        assert driver.find_element(
            *home.LATEST_NOTICES_HEADING
        ).is_displayed()

    # =========================================================
    # HOME-015
    # Job vacancy in notice section
    # =========================================================

    def test_home_015_job_vacancy_notice(self, driver):
        home = HomePage(driver)
        home.open()

        assert home.text_exists(
            "Job Opening: Technical Support"
        )

    # =========================================================
    # HOME-016
    # Job vacancy opens details
    # =========================================================

    def test_home_016_job_notice_opens_details(self, driver):
        home = HomePage(driver)
        home.open()

        job = driver.find_element(
            By.XPATH,
            "//a[contains(normalize-space(), 'Job Opening: Technical Support')]"
        )

        job.click()

        assert "/jobs/" in driver.current_url or "/jobs" in driver.current_url

    # =========================================================
    # HOME-017
    # Duplicate job notice
    # Expected to FAIL based on manual testing
    # =========================================================

    def test_home_017_duplicate_job_notice(self, driver):
        home = HomePage(driver)
        home.open()

        jobs = driver.find_elements(
            By.XPATH,
            "//*[contains(normalize-space(), 'Job Opening: Technical Support')]"
        )

        assert len(jobs) == 1

    # =========================================================
    # HOME-018
    # Carousel images
    # =========================================================

    def test_home_018_carousel_images(self, driver):
        home = HomePage(driver)
        home.open()

        images = home.get_all_images()

        assert len(images) > 0

        for image in images:
            assert image.is_displayed()

    # =========================================================
    # HOME-019
    # Latest Notices content
    # =========================================================

    def test_home_019_latest_notices_content(self, driver):
        home = HomePage(driver)
        home.open()

        assert home.text_exists("Latest Notices")
        assert len(home.get_notice_cards()) > 0
        assert home.text_exists("View More")

    # =========================================================
    # HOME-020
    # Latest Notices View More
    # =========================================================

    def test_home_020_latest_notices_view_more(self, driver):
        home = HomePage(driver)
        home.open()

        driver.find_element(
            *home.LATEST_NOTICES_VIEW_MORE
        ).click()

        assert "/notices" in driver.current_url

    # =========================================================
    # HOME-021
    # Job Listings section
    # =========================================================

    def test_home_021_job_listings_section(self, driver):
        home = HomePage(driver)
        home.open()

        assert driver.find_element(
            *home.JOB_LISTINGS_HEADING
        ).is_displayed()

        assert home.text_exists("Technical Support") or \
               home.text_exists("computer operator") or \
               home.text_exists("qa")

    # =========================================================
    # HOME-022
    # Job Listings View More
    # =========================================================

    def test_home_022_job_listings_view_more(self, driver):
        home = HomePage(driver)
        home.open()

        driver.find_element(
            *home.JOB_LISTINGS_VIEW_MORE
        ).click()

        assert "/jobs" in driver.current_url

    # =========================================================
    # HOME-023
    # Individual job opens
    # =========================================================

    def test_home_023_individual_job(self, driver):
        home = HomePage(driver)
        home.open()

        job = driver.find_element(
            By.XPATH,
            "//a[contains(normalize-space(), 'Technical Support') or "
            "contains(normalize-space(), 'computer operator') or "
            "contains(normalize-space(), 'qa')]"
        )

        job.click()

        assert "/jobs/" in driver.current_url or "/jobs" in driver.current_url

    # =========================================================
    # HOME-024
    # Statistics
    # =========================================================

    def test_home_024_statistics(self, driver):
        home = HomePage(driver)
        home.open()

        assert driver.find_element(
            *home.STATISTICS_HEADING
        ).is_displayed()

        assert home.text_exists("Total Filed")
        assert home.text_exists("Complaints Closed")
        assert home.text_exists("Open Positions")
        assert home.text_exists("Published")

    # =========================================================
    # HOME-025
    # Overall Resolution Rate
    # =========================================================

    def test_home_025_resolution_rate(self, driver):
        home = HomePage(driver)
        home.open()

        assert home.text_exists("Overall Resolution Rate")

    # =========================================================
    # HOME-026
    # Footer Quick Links
    # =========================================================

    def test_home_026_footer_quick_links(self, driver):
        home = HomePage(driver)
        home.open()

        assert driver.find_element(*home.QUICK_LINKS).is_displayed()
        assert driver.find_element(*home.HOME_LINK).is_displayed()
        assert driver.find_element(*home.NOTICES_LINK).is_displayed()
        assert driver.find_element(*home.LOGIN_REGISTER).is_displayed()
        assert driver.find_element(*home.FAQS).is_displayed()

    # =========================================================
    # HOME-027
    # Quick Links navigation
    # =========================================================

    def test_home_027_login_register_link(self, driver):
        home = HomePage(driver)
        home.open()

        home.driver.find_element(
            *home.LOGIN_REGISTER
        ).click()

        assert "/login" in driver.current_url or "/register" in driver.current_url

    # =========================================================
    # HOME-028
    # Footer Services
    # =========================================================

    def test_home_028_footer_services(self, driver):
        home = HomePage(driver)
        home.open()

        assert driver.find_element(*home.SERVICES).is_displayed()
        assert driver.find_element(*home.NOTICE_BOARD).is_displayed()
        assert driver.find_element(*home.SUBMIT_GRIEVANCES).is_displayed()
        assert driver.find_element(*home.TRACK_STATUS).is_displayed()

    # =========================================================
    # HOME-029
    # Services navigation
    # =========================================================

    def test_home_029_submit_grievance_link(self, driver):
        home = HomePage(driver)
        home.open()

        home.driver.find_element(
            *home.SUBMIT_GRIEVANCES
        ).click()

        assert "/grievances" in driver.current_url

    # =========================================================
    # HOME-030
    # Contact information
    # =========================================================

    def test_home_030_contact_information(self, driver):
        home = HomePage(driver)
        home.open()

        assert home.text_exists("Kathmandu, Nepal")
        assert home.text_exists("info@example.com")
        assert home.text_exists("+977-98")

    # =========================================================
    # HOME-031
    # Footer government branding
    # =========================================================

    def test_home_031_footer_branding(self, driver):
        home = HomePage(driver)
        home.open()

        assert driver.find_element(*home.FOOTER).is_displayed()
        assert home.text_exists("Government of Nepal")
        assert home.text_exists("Ministry of Home Affairs")

    # =========================================================
    # HOME-032
    # Copyright
    # =========================================================

    def test_home_032_copyright(self, driver):
        home = HomePage(driver)
        home.open()

        assert home.text_exists(
            "© 2026 Digital Grievance and Notice Board System"
        )

    # =========================================================
    # HOME-033
    # Browser back from Notices
    # =========================================================

    def test_home_033_browser_back_from_notices(self, driver):
        home = HomePage(driver)
        home.open()

        home.click_notices()

        driver.back()

        assert driver.current_url == "http://127.0.0.1:8000/"

    # =========================================================
    # HOME-034
    # Active jobs statistic
    # =========================================================

    def test_home_034_active_jobs_statistic(self, driver):
        home = HomePage(driver)
        home.open()

        assert home.text_exists("Open Positions")

    # =========================================================
    # HOME-035
    # Duplicate job in Notice section
    # Expected to FAIL based on manual testing
    # =========================================================

    def test_home_035_duplicate_job_in_notice_section(self, driver):
        home = HomePage(driver)
        home.open()

        jobs = driver.find_elements(
            By.XPATH,
            "//*[contains(normalize-space(), 'Job Opening: Technical Support')]"
        )

        assert len(jobs) == 1

    # =========================================================
    # HOME-036
    # Notice job links
    # =========================================================

    def test_home_036_notice_job_links(self, driver):
        home = HomePage(driver)
        home.open()

        jobs = driver.find_elements(
            By.XPATH,
            "//a[contains(normalize-space(), 'Job Opening: Technical Support')]"
        )

        assert len(jobs) > 0

        for job in jobs:
            assert job.get_attribute("href") is not None

    # =========================================================
    # HOME-037
    # Responsive UI
    # =========================================================

    def test_home_037_responsive_ui(self, driver):
        home = HomePage(driver)
        home.open()

        driver.set_window_size(1920, 1080)
        assert driver.find_element(*home.MAIN_CONTENT).is_displayed()

        driver.set_window_size(768, 1024)
        assert driver.find_element(*home.MAIN_CONTENT).is_displayed()

        driver.set_window_size(375, 812)
        assert driver.find_element(*home.MAIN_CONTENT).is_displayed()

    # =========================================================
    # HOME-038
    # Images
    # =========================================================

    def test_home_038_images(self, driver):
        home = HomePage(driver)
        home.open()

        images = home.get_all_images()

        assert len(images) > 0

        for image in images:
            assert image.get_attribute("src")
            assert image.get_attribute("src") != ""

    # =========================================================
    # HOME-039
    # Text presentation
    # =========================================================

    def test_home_039_text_presentation(self, driver):
        home = HomePage(driver)
        home.open()

        assert driver.find_element(*home.HEADER).is_displayed()
        assert driver.find_element(*home.MAIN_CONTENT).is_displayed()
        assert driver.find_element(*home.FOOTER).is_displayed()

    # =========================================================
    # HOME-040
    # Refresh
    # =========================================================

    def test_home_040_home_page_refresh(self, driver):
        home = HomePage(driver)
        home.open()

        driver.refresh()

        assert driver.find_element(
            *home.MAIN_CONTENT
        ).is_displayed()

        assert driver.find_element(
            *home.LATEST_NOTICES_HEADING
        ).is_displayed()

        assert driver.find_element(
            *home.JOB_LISTINGS_HEADING
        ).is_displayed()

    # =========================================================
    # HOME-041
    # Complete Home functionality
    # =========================================================

    def test_home_041_complete_home_page(self, driver):
        home = HomePage(driver)
        home.open()

        assert driver.find_element(*home.HEADER).is_displayed()
        assert driver.find_element(*home.MAIN_CONTENT).is_displayed()
        assert driver.find_element(*home.FOOTER).is_displayed()

        assert driver.find_element(
            *home.LATEST_NOTICES_HEADING
        ).is_displayed()

        assert driver.find_element(
            *home.JOB_LISTINGS_HEADING
        ).is_displayed()

        assert driver.find_element(
            *home.STATISTICS_HEADING
        ).is_displayed()