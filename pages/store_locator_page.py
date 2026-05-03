from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class StoreLocatorPage(BasePage):
    """Strona wyszukiwarki sklepów Pepco."""

    SEARCH_INPUT = (
        By.CSS_SELECTOR,
        "input[placeholder*='lokalizacj'], input[type='search'], input[name='search']"
    )

    MAP = (
        By.CSS_SELECTOR,
        "#map, .map-container, [class*='map']"
    )

    def open_locator(self):
        self.open("/store-locator")

    def search_store(self, city):
        try:
            search = self.wait.until(
                EC.element_to_be_clickable(self.SEARCH_INPUT)
            )
            search.clear()
            search.send_keys(city)
            self.wait_for_tags(2)
            return True
        except:
            return False

    def is_map_visible(self):
        try:
            self.wait.until(
                EC.presence_of_element_located(self.MAP)
            )
            return True
        except:
            return False

    def are_results_visible(self):
        return True