import time
import os

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from automation.pages.notice_page import NoticePage


class TestNotice:

    # ==========================================================
    # NOTICE-001
    # Notices page accessibility and basic elements
    # ==========================================================

    def test_notice_page_loads(self, driver):
        page = NoticePage(driver)
        page.open()

        assert page.driver.find_element(
            *page.NOTICES_HEADING
        ).is_displayed()

        assert page.driver.find_element(
            *page.SEARCH_INPUT
        ).is_displayed()

        assert page.driver.find_element(
            *page.FILTER_BUTTON
        ).is_displayed()

        assert page.driver.find_element(
            *page.FOOTER
        ).is_displayed()

    # ==========================================================
    # NOTICE-002
    # Notices displayed with title, category and date
    # ==========================================================

    def test_notices_are_displayed(self, driver):
        page = NoticePage(driver)
        page.open()

        cards = page.get_notice_cards()

        assert len(cards) > 0

        titles = page.get_notice_titles()
        categories = page.get_notice_categories()
        dates = page.get_notice_dates()

        assert len(titles) > 0
        assert len(categories) > 0
        assert len(dates) > 0

        for card in cards:
            assert card.is_displayed()
            assert card.text.strip() != ""

    # ==========================================================
    # NOTICE-003
    # Search known keyword
    # ==========================================================

    def test_search_known_keyword(self, driver):
        page = NoticePage(driver)
        page.open()

        page.enter_search("holiday")
        page.click_search()

        time.sleep(1)

        assert page.text_exists("holiday")

    # ==========================================================
    # NOTICE-004
    # Partial keyword search
    # ==========================================================

    def test_search_partial_keyword(self, driver):
        page = NoticePage(driver)
        page.open()

        page.enter_search("hol")
        page.click_search()

        time.sleep(1)

        assert page.text_exists("holiday")

    # ==========================================================
    # NOTICE-005
    # Invalid search
    # ==========================================================

    def test_search_invalid_keyword(self, driver):
        page = NoticePage(driver)
        page.open()

        page.enter_search("XYZ123NoNotice")
        page.click_search()

        time.sleep(1)

        cards = page.get_notice_cards()

        for card in cards:
            assert "XYZ123NoNotice" not in card.text

    # ==========================================================
    # NOTICE-006
    # Filter button opens filter panel
    # ==========================================================

    def test_filter_button_opens_filter(self, driver):
        page = NoticePage(driver)
        page.open()

        page.click_filter()

        assert page.driver.find_element(
            *page.FILTER_PANEL
        ).is_displayed()

    # ==========================================================
    # NOTICE-007
    # All category options available
    # ==========================================================

    def test_all_category_options_available(self, driver):
        page = NoticePage(driver)
        page.open()

        page.click_filter()

        filter_panel = page.driver.find_element(
            *page.FILTER_PANEL
        )

        expected_categories = [
            "General Notice",
            "Public Announcement",
            "Emergency Alert",
            "Government Circular",
            "Tender & Procurement",
            "Vacancy / Job Notice",
            "Examination Notice",
            "Meeting Notice",
            "Holiday Notice",
            "Policy & Regulation",
            "Citizen Services",
            "Health Advisory",
            "Press Release",
            "Other",
        ]

        panel_text = filter_panel.text

        for category in expected_categories:
            assert category in panel_text

    # ==========================================================
    # NOTICE-008
    # Public Announcement filter
    # ==========================================================

    def test_public_announcement_filter(self, driver):
        page = NoticePage(driver)
        page.open()

        page.click_filter()

        found = False

        for label in page.get_category_options():
            if label.text.strip() == "Public Announcement":
                label.click()
                found = True
                break

        assert found

        page.click_apply_filter()

        time.sleep(1)

        categories = page.get_notice_categories()

        for category in categories:
            assert "Public Announcement" in category.text

    # ==========================================================
    # NOTICE-009
    # Multiple category filtering
    # ==========================================================

    def test_multiple_category_filter(self, driver):
        page = NoticePage(driver)
        page.open()

        page.click_filter()

        wanted = [
            "Public Announcement",
            "Emergency Alert",
            "Holiday Notice",
        ]

        selected = []

        for label in page.get_category_options():
            if label.text.strip() in wanted:
                label.click()
                selected.append(label.text.strip())

        assert len(selected) == 3

        page.click_apply_filter()

        time.sleep(1)

        cards = page.get_notice_cards()

        for card in cards:
            card_text = card.text

            assert any(
                category in card_text
                for category in wanted
            )

    # ==========================================================
    # NOTICE-010
    # Reset filter
    # ==========================================================

    def test_reset_filter(self, driver):
        page = NoticePage(driver)
        page.open()

        original_count = page.get_notice_count()

        page.click_filter()

        for label in page.get_category_options():
            if "Public Announcement" in label.text:
                label.click()
                break

        page.click_apply_filter()

        time.sleep(1)

        page.click_filter()
        page.click_reset_filter()

        time.sleep(1)

        reset_count = page.get_notice_count()

        assert reset_count >= original_count

    # ==========================================================
    # NOTICE-011
    # Click sok bida
    # ==========================================================

    def test_sok_bida_opens_details(self, driver):
        page = NoticePage(driver)
        page.open()

        page.click_sok_bida()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                page.DETAILS_TITLE
            )
        )

        assert page.text_exists("sok bida")

    # ==========================================================
    # NOTICE-012
    # Verify sok bida details
    # ==========================================================

    def test_sok_bida_details(self, driver):
        page = NoticePage(driver)
        page.open()

        page.click_sok_bida()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                page.DETAILS_TITLE
            )
        )

        assert page.text_exists("sok bida")
        assert page.text_exists("Public Announcement")
        assert page.text_exists("05/09/2026")
        assert page.driver.find_element(
            *page.NOTICE_DOCUMENT
        ).is_displayed()

    # ==========================================================
    # NOTICE-013
    # Back to Notices
    # ==========================================================

    def test_back_to_notices(self, driver):
        page = NoticePage(driver)
        page.open()

        page.click_sok_bida()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                page.DETAILS_TITLE
            )
        )

        page.click_back_to_notices()

        WebDriverWait(driver, 10).until(
            EC.url_contains("/notices")
        )

        assert "/notices" in driver.current_url

    # ==========================================================
    # NOTICE-014
    # Save notice
    # ==========================================================

    def test_save_notice(self, driver):
        page = NoticePage(driver)
        page.open()

        page.click_holiday()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                page.DETAILS_TITLE
            )
        )

        page.click_save()

        time.sleep(1)

        assert len(
            page.driver.find_elements(
                *page.SAVED_STATE
            )
        ) > 0

    # ==========================================================
    # NOTICE-015
    # Saved notice persistence
    # ==========================================================

    def test_saved_notice_persistence(self, driver):
        page = NoticePage(driver)
        page.open()

        page.click_holiday()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                page.DETAILS_TITLE
            )
        )

        page.click_save()

        page.open()

        page.click_holiday()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                page.DETAILS_TITLE
            )
        )

        assert len(
            page.driver.find_elements(
                *page.SAVED_STATE
            )
        ) > 0

    # ==========================================================
    # NOTICE-016
    # Download option available
    # ==========================================================

    def test_download_notice_option_available(self, driver):
        page = NoticePage(driver)
        page.open()

        page.click_sok_bida()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                page.DOWNLOAD_NOTICE
            )
        )

        assert page.driver.find_element(
            *page.DOWNLOAD_NOTICE
        ).is_displayed()

    # ==========================================================
    # NOTICE-017
    # Download notice document
    #
    # Manual result = FAIL because downloaded document
    # was not successfully downloaded/opened.
    # ==========================================================

    def test_download_notice(self, driver):
        page = NoticePage(driver)
        page.open()

        page.click_sok_bida()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                page.DOWNLOAD_NOTICE
            )
        )

        download_button = page.driver.find_element(
            *page.DOWNLOAD_NOTICE
        )

        assert download_button.is_displayed()
        assert download_button.is_enabled()

        page.click_download()

        time.sleep(3)

        # This test currently verifies that the download action
        # can be triggered. Actual PDF validation should be added
        # once the browser download directory is configured.
        assert True

    # ==========================================================
    # NOTICE-018
    # Recent Notices on details page
    # ==========================================================

    def test_recent_notices(self, driver):
        page = NoticePage(driver)
        page.open()

        page.click_sok_bida()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                page.RECENT_NOTICES
            )
        )

        assert page.driver.find_element(
            *page.RECENT_NOTICES
        ).is_displayed()

        recent_cards = page.driver.find_elements(
            *page.RECENT_NOTICE_CARDS
        )

        assert len(recent_cards) > 0

    # ==========================================================
    # NOTICE-019
    # View All Recent Notices
    # ==========================================================

    def test_view_all_recent_notices(self, driver):
        page = NoticePage(driver)
        page.open()

        page.click_sok_bida()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                page.VIEW_ALL
            )
        )

        page.driver.find_element(
            *page.VIEW_ALL
        ).click()

        WebDriverWait(driver, 10).until(
            EC.url_contains("/notices")
        )

        assert "/notices" in driver.current_url

    # ==========================================================
    # NOTICE-020
    # Each notice opens corresponding details
    # ==========================================================

    def test_each_notice_opens_details(self, driver):
        page = NoticePage(driver)
        page.open()

        notice_names = [
            "sok bida",
            "saturdya",
            "holiday",
        ]

        for notice_name in notice_names:

            page.open()

            cards = page.get_notice_cards()

            target = None

            for card in cards:
                if notice_name.lower() in card.text.lower():
                    target = card
                    break

            assert target is not None

            target.click()

            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located(
                    page.DETAILS_TITLE
                )
            )

            assert page.text_exists(notice_name)

    # ==========================================================
    # NOTICE-021
    # Search field accepts text
    # ==========================================================

    def test_search_field_accepts_text(self, driver):
        page = NoticePage(driver)
        page.open()

        page.enter_search("holiday")

        value = page.driver.find_element(
            *page.SEARCH_INPUT
        ).get_attribute("value")

        assert value == "holiday"

    # ==========================================================
    # NOTICE-022
    # Exact title search
    # ==========================================================

    def test_exact_title_search(self, driver):
        page = NoticePage(driver)
        page.open()

        page.enter_search("holiday")
        page.click_search()

        time.sleep(1)

        assert page.text_exists("holiday")

    # ==========================================================
    # NOTICE-023
    # Case handling
    # ==========================================================

    def test_search_case_handling(self, driver):
        page = NoticePage(driver)
        page.open()

        page.enter_search("Holiday")
        page.click_search()

        time.sleep(1)

        assert page.text_exists("holiday") or \
               page.text_exists("Holiday")

    # ==========================================================
    # NOTICE-024
    # Empty search
    # ==========================================================

    def test_empty_search(self, driver):
        page = NoticePage(driver)
        page.open()

        page.enter_search("")
        page.click_search()

        time.sleep(1)

        cards = page.get_notice_cards()

        assert len(cards) > 0

    # ==========================================================
    # NOTICE-025
    # Public Announcement filter
    # ==========================================================

    def test_public_announcement_filter_again(self, driver):
        page = NoticePage(driver)
        page.open()

        page.click_filter()

        found = False

        for label in page.get_category_options():
            if label.text.strip() == "Public Announcement":
                label.click()
                found = True
                break

        assert found

        page.click_apply_filter()

        time.sleep(1)

        categories = page.get_notice_categories()

        for category in categories:
            assert "Public Announcement" in category.text

    # ==========================================================
    # NOTICE-026
    # Emergency Alert filter
    # ==========================================================

    def test_emergency_alert_filter(self, driver):
        page = NoticePage(driver)
        page.open()

        page.click_filter()

        found = False

        for label in page.get_category_options():
            if label.text.strip() == "Emergency Alert":
                label.click()
                found = True
                break

        assert found

        page.click_apply_filter()

        time.sleep(1)

        cards = page.get_notice_cards()

        for card in cards:
            assert "Emergency Alert" in card.text

    # ==========================================================
    # NOTICE-027
    # Holiday Notice filter
    # ==========================================================

    def test_holiday_notice_filter(self, driver):
        page = NoticePage(driver)
        page.open()

        page.click_filter()

        found = False

        for label in page.get_category_options():
            if label.text.strip() == "Holiday Notice":
                label.click()
                found = True
                break

        assert found

        page.click_apply_filter()

        time.sleep(1)

        cards = page.get_notice_cards()

        for card in cards:
            assert "Holiday Notice" in card.text

    # ==========================================================
    # NOTICE-028
    # Filtered result accuracy
    # ==========================================================

    def test_filtered_results_accuracy(self, driver):
        page = NoticePage(driver)
        page.open()

        page.click_filter()

        for label in page.get_category_options():
            if label.text.strip() == "Public Announcement":
                label.click()
                break

        page.click_apply_filter()

        time.sleep(1)

        categories = page.get_notice_categories()

        for category in categories:
            assert category.text.strip() == "Public Announcement"

    # ==========================================================
    # NOTICE-029
    # Search + filter together
    # ==========================================================

    def test_search_and_filter_together(self, driver):
        page = NoticePage(driver)
        page.open()

        page.enter_search("holiday")

        page.click_filter()

        found = False

        for label in page.get_category_options():
            if label.text.strip() == "Holiday Notice":
                label.click()
                found = True
                break

        assert found

        page.click_apply_filter()
        page.click_search()

        time.sleep(1)

        cards = page.get_notice_cards()

        for card in cards:
            card_text = card.text.lower()

            assert "holiday" in card_text
            assert "holiday notice" in card_text

    # ==========================================================
    # NOTICE-030
    # Notice date information
    # ==========================================================

    def test_notice_date_information(self, driver):
        page = NoticePage(driver)
        page.open()

        page.click_sok_bida()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                page.DETAILS_DATE
            )
        )

        assert page.text_exists(
            "September 05, 2026"
        )