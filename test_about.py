from selenium.webdriver.common.by import By


class AboutPage:

    def __init__(self, driver):
        self.driver = driver

    # =========================================================
    # MAIN PAGE
    # =========================================================

    ABOUT_MAIN = (By.TAG_NAME, "main")

    ABOUT_HEADING = (
        By.XPATH,
        "//*[normalize-space()='About the Digital Grievance and Notice Board System']"
    )

    MISSION_HEADING = (
        By.XPATH,
        "//*[normalize-space()='Our Mission']"
    )

    WHAT_WE_DO_HEADING = (
        By.XPATH,
        "//*[normalize-space()='What We Do']"
    )

    OBJECTIVES_HEADING = (
        By.XPATH,
        "//*[normalize-space()='Objectives']"
    )

    HOW_IT_WORKS = (
        By.XPATH,
        "//*[normalize-space()='How It Works']"
    )

    GRIEVANCE_FLOW = (
        By.XPATH,
        "//*[contains(normalize-space(), 'Grievance Submission Flow')]"
    )

    NOTICE_FLOW = (
        By.XPATH,
        "//*[contains(normalize-space(), 'Notice Publication Flow')]"
    )

    KEY_FEATURES = (
        By.XPATH,
        "//*[normalize-space()='Key Features']"
    )

    CITIZEN_FEATURES = (
        By.XPATH,
        "//*[normalize-space()='Citizen Features']"
    )

    ADMIN_FEATURES = (
        By.XPATH,
        "//*[normalize-space()='Administrative Features']"
    )

    VISION_HEADING = (
        By.XPATH,
        "//*[normalize-space()='Our Vision']"
    )

    # =========================================================
    # FOOTER
    # =========================================================

    FOOTER = (By.TAG_NAME, "footer")

    # =========================================================
    # METHODS
    # =========================================================

    def open(self):
        self.driver.get(
            "http://127.0.0.1:8000/about/"
        )

    def get_about_heading(self):
        return self.driver.find_element(
            *self.ABOUT_HEADING
        ).text

    def get_main(self):
        return self.driver.find_element(
            *self.ABOUT_MAIN
        )

    def is_mission_displayed(self):
        return self.driver.find_element(
            *self.MISSION_HEADING
        ).is_displayed()

    def is_what_we_do_displayed(self):
        return self.driver.find_element(
            *self.WHAT_WE_DO_HEADING
        ).is_displayed()

    def is_objectives_displayed(self):
        return self.driver.find_element(
            *self.OBJECTIVES_HEADING
        ).is_displayed()

    def is_how_it_works_displayed(self):
        return self.driver.find_element(
            *self.HOW_IT_WORKS
        ).is_displayed()

    def is_grievance_flow_displayed(self):
        return self.driver.find_element(
            *self.GRIEVANCE_FLOW
        ).is_displayed()

    def is_notice_flow_displayed(self):
        return self.driver.find_element(
            *self.NOTICE_FLOW
        ).is_displayed()

    def is_key_features_displayed(self):
        return self.driver.find_element(
            *self.KEY_FEATURES
        ).is_displayed()

    def is_citizen_features_displayed(self):
        return self.driver.find_element(
            *self.CITIZEN_FEATURES
        ).is_displayed()

    def is_admin_features_displayed(self):
        return self.driver.find_element(
            *self.ADMIN_FEATURES
        ).is_displayed()

    def is_vision_displayed(self):
        return self.driver.find_element(
            *self.VISION_HEADING
        ).is_displayed()

    def is_footer_displayed(self):
        return self.driver.find_element(
            *self.FOOTER
        ).is_displayed()