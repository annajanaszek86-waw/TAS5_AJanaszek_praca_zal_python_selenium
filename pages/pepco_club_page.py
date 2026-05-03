from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class PepcoClubPage(BasePage):
    """Strona Pepco Club."""

    TITLE = (By.CSS_SELECTOR, "h1")

    APP_STORE = (By.XPATH, "//a[contains(@href,'apple.com')]")
    GOOGLE_PLAY = (By.XPATH, "//a[contains(@href,'play.google.com')]")

    def open_club(self):
        """Otwiera stronę Pepco Club."""
        self.open("/pepco-club")

    def is_title_visible(self):
        """Sprawdza czy strona się załadowała."""
        try:
            self.wait.until(
                EC.visibility_of_element_located(self.TITLE)
            )
            return True
        except:
            return False

    def get_link(self, selector):
        """Zwraca pierwszy link dla danego selektora."""
        elements = self.driver.find_elements(*selector)

        if elements:
            return elements[0].get_attribute("href")

        return None

    def has_link(self, selector):
        """Sprawdza czy link istnieje."""
        return len(self.driver.find_elements(*selector)) > 0