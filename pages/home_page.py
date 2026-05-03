from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class HomePage(BasePage):
    """Strona główna Pepco."""

    LOGO = (By.CSS_SELECTOR, "a.logo, img[alt*='Pepco'], img[alt*='pepco']")

    def open_home(self):
        """Otwiera stronę główną."""
        self.open("/")

    def is_logo_visible(self):
        """Sprawdza, czy logo jest widoczne."""
        try:
            self.wait.until(
                EC.visibility_of_element_located(self.LOGO)
            )
            return True
        except:
            return False

    def go_to_category(self, category_name):
        """Klika kategorię w menu głównym."""
        category_link = (
            By.XPATH,
            f"//nav//a[contains(., '{category_name}')]"
        )

        try:
            link = self.wait.until(
                EC.element_to_be_clickable(category_link)
            )
            link.click()
            return True
        except:
            return False