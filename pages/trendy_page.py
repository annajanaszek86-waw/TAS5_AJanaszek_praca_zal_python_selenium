from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class TrendyPage(BasePage):
    """Strona gazetki / trendy Pepco."""

    TITLE = (By.CSS_SELECTOR, "h1")
    PRODUCT_LINK = (By.CSS_SELECTOR, "a[href*='/products/']")

    def open_trendy(self):
        """Otwiera stronę gazetki."""
        self.open("/trendy/oferta-gazetkowa")

    def get_title(self):
        """Zwraca tytuł strony."""
        try:
            title = self.wait.until(
                EC.visibility_of_element_located(self.TITLE)
            )
            return title.text
        except:
            return None

    def get_product_links(self):
        """Zwraca listę linków produktów."""
        try:
            self.wait.until(
                EC.presence_of_element_located(self.PRODUCT_LINK)
            )
            links = self.driver.find_elements(*self.PRODUCT_LINK)
            return [l.get_attribute("href") for l in links]
        except:
            return []

    def are_products_visible(self):
        """Sprawdza czy są produkty."""
        return len(self.get_product_links()) > 0

    def click_product(self, index=0):
        try:
            products = self.wait.until(
                EC.presence_of_all_elements_located(self.PRODUCT_LINK)
            )

            if index < len(products):
                product = products[index]
                self.driver.execute_script("arguments[0].scrollIntoView(true);", product)
                self.wait_for_tags(1)
                self.driver.execute_script("arguments[0].click();", product)
                return True

            return False
        except:
            return False